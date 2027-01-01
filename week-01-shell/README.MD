# count-fastq.sh

A small Bash script that counts the reads in a FASTQ file and checks that the file is structurally sound while doing so. It accepts plain or compressed input, reads from a file or from standard input, and never modifies the input.

Written as the Week 1 project of a self-directed genomics study plan.

## Usage

```bash
./count-fastq.sh sample.fastq
./count-fastq.sh sample.fastq.gz
zcat sample.fastq.gz | ./count-fastq.sh
```

### Output

On success, one line is printed to standard output: the read count, then the file name (path stripped).

```
1250000 sample.fastq.gz
```

When the input is piped in, the name is reported as `stdin`.

Errors go to standard error, and the script exits with status 1. Because the output is a single line, it is easy to capture or append to a summary file:

```bash
./count-fastq.sh sample.fastq >> read_counts.txt
count=$(./count-fastq.sh sample.fastq | cut -d ' ' -f 1)
```

## Requirements

- Bash
- awk
- `file` (used to detect compression from the file contents)
- `gzip`, `bzip2`, or `xz`, depending on which compressed formats you use

## How it works

1. **Argument checks.** Confirms that a readable regular file was given, or that data is being piped in. Prints a usage message otherwise.
2. **Compression detection.** Uses `file --brief --mime-type` to look at the file's contents rather than trusting its extension, so a gzipped file with the wrong name is still handled. Supported: plain text, gzip, bzip2, xz.
3. **Single streaming pass.** The decompressed data is piped into one awk program that validates and counts in the same read.
4. **Result.** If validation passes, the read count is printed. If not, the first problem found is reported and nothing is counted.

### Why the line count is divided by four

Each FASTQ record takes exactly four lines:

| Line | Content |
|------|---------|
| 1 | Header, beginning with `@` |
| 2 | Sequence |
| 3 | Separator, beginning with `+` |
| 4 | Quality scores, the same length as the sequence |

So the number of reads is the number of lines divided by four.

### Why it counts records instead of using `wc -l` on the raw file, or counting `@` lines

- `wc -l` counts newline characters. A file whose last line has no trailing newline is under-counted by one, and a valid file could be wrongly rejected. Counting records in awk avoids that.
- Counting lines that start with `@` over-counts, because quality lines can also begin with `@`. The script checks the position of each line within its record instead.
- Run directly on a compressed file, `wc -l` counts bytes that happen to equal newline characters in the compressed data, which gives a meaningless number that can look plausible.

## What is validated

The script checks that:

- Line 1 of every record starts with `@`.
- Line 3 of every record starts with `+`.
- The sequence and quality lines of each record have the same length.
- The total number of lines is a multiple of four.
- The file is not empty (an empty file is treated as an error, not as "0 reads").

### What is not validated

This is a sanity check, not a full FASTQ validator. It does not check that:

- Sequence characters are valid bases.
- Quality characters fall in a legal range for the encoding.
- The text after `+` matches the header.
- Paired files (R1 and R2) contain matching reads.

A blank line at the end of a file will be reported as a malformed record.

## Behaviour and design decisions

- **The input is never modified.** Data is streamed, not decompressed to disk, and no files are created or renamed.
- **Piped input is written to a temporary file** so the content can be inspected to detect compression. The file is removed when the script exits. Very large piped inputs therefore need free space in the temporary directory, and nothing is processed until the whole stream has arrived.
- **Only the first argument is used.** Extra arguments are not checked.
- **Unsupported file types are rejected** before validation. A file whose detected type is not plain text, empty, gzip, bzip2, or xz produces an error.
- **Exit status** is 0 on success and 1 on any failure. Failures include unreadable input, an unsupported type, a malformed record, and a truncated or corrupt compressed file.
- **Strict mode** (`set -euo pipefail`) is on, so a failure in the decompressor is not hidden by the stages after it.

## Testing

Test files live in `tests/` and were built from a single small source file, so every valid variant should give the same count.

| Test input | Expected result |
|------------|-----------------|
| 3-read plain FASTQ | `3 <name>` |
| Same file gzipped, bzip2-compressed, xz-compressed | `3 <name>`, same as above |
| Compressed file with no extension or the wrong one | `3 <name>` (detected by content) |
| Same data piped in with `zcat file.gz \|` | `3 stdin` |
| File with no trailing newline | `3 <name>`, file unchanged |
| Empty file | Error, exit 1 |
| Line 1 of a record missing `@` | One error naming the line, exit 1 |
| Line 3 of a record missing `+` | One error naming the line, exit 1 |
| Quality line one character too long | One error naming the line, exit 1 |
| File with one line deleted | Error, exit 1 |
| Truncated gzip file | Error, exit 1 |
| Nonexistent file, directory, unreadable file | Error, exit 1 |
| No argument in an interactive terminal | Usage message, exit 1 |

To confirm that the input is untouched, compare checksums before and after a run (`md5sum`) and check that no extra files appear in the directory.

## Known limitations

- Piped input is spooled to disk (see above).
- The `file` command must be installed, and its output can vary slightly between systems.
- Validation is shallow, as described in "What is not validated".
- All failures share exit status 1, so a caller cannot tell an unreadable file from an invalid one without reading the message.

## What I learned

- Counting newlines is not the same as counting records, and the difference shows up with missing final newlines and compressed input.
- A script that reads data should not write to it. In-place decompression silently destroys the original.
- Under `set -e`, awk's `exit` still runs its `END` block, so failures need an explicit flag to avoid printing a misleading count.
- Detecting file types by content is more reliable than trusting extensions.
- Error messages belong on standard error, and failures need a non-zero exit status, or pipelines will treat them as successes.

## Possible improvements

- Detect gzip by checking the first bytes directly instead of depending on `file`.
- Use distinct exit codes for "unreadable input" and "invalid FASTQ".
- Handle gzip streams without writing piped data to disk.
- Report which stage failed (decompression or validation).
- Support multiple input files and paired-end consistency checks.

