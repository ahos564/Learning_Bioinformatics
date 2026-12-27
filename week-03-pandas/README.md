# Week 3: Filtering and summarising ClinVar variants with pandas

Loads the ClinVar `variant_summary` table with pandas, 'Epilepsy_Genes' filters for all phenotypes with epilepsy, 'Gene_Count' describes how many variant entries there are per gene,[add more] and summarises the result.

Part of a self-directed genomics study plan. The goal this week was to practise loading, filtering, and summarising a real variant table, and to document the process so it can be reproduced.

> Replace everything in [square brackets] with your own details, and delete any section you did not do.

## Data

| Item | Detail |
|------|--------|
| Source | ClinVar `variant_summary.txt.gz` |
| URL | https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/variant_summary.txt.gz |
| Download date | [YYYY-MM-DD] |
| Genome assembly used | [GRCh38 or GRCh37] |
| File size | [compressed size / number of rows] |

ClinVar refreshes this file monthly, so results will change over time. The downloaded file is **not** included in this repo because of its size. To reproduce the analysis, download it from the URL above and place it in `data/`.

## Repo layout

```
week-03-pandas/
├── README.md
├── data/                  # not committed; put variant_summary.txt.gz here
├── [script_or_notebook]   # your analysis file
└── output/
    ├── [filtered_table]   # filtered variants
    └── [summary_table]    # counts per category
```

## How to run

1. Download the file (see Data) into `data/`.
2. Install requirements: Python [version], pandas [version].
3. Run: `[your command, e.g. python filter_clinvar.py]`

## Method

### Filtering criteria

| Step | Criterion | Reason | Rows remaining |
|------|-----------|--------|----------------|
| 0 | Full file as downloaded | Starting point | [n] |
| 1 | [e.g. Assembly = GRCh38] | [The file contains rows for more than one assembly, so this avoids double counting] | [n] |
| 2 | [e.g. Gene symbol = BRCA1] | [reason] | [n] |
| 3 | [e.g. Clinical significance is Pathogenic or Likely pathogenic] | [reason] | [n] |
| 4 | [optional: review status filter] | [reason] | [n] |

### Decisions I had to make

Note the judgement calls, because they change the numbers:

- **Combined categories.** How did you treat labels such as "Pathogenic/Likely pathogenic" or "Pathogenic; risk factor"? [your decision]
- **Conflicting interpretations.** Were these included or excluded? [your decision]
- **Review status.** Did you filter on it? ClinVar entries range from a single submitter with no criteria to expert panel review. [your decision]
- **Missing values.** How did you handle rows with blank values in the columns you filtered on? [your decision]
- **Column names.** The header may start with a `#` character on the first column, so check the exact names in your file before filtering.

### Sanity checks

- [ ] Row counts before and after each step make sense
- [ ] Looked at a sample of rows by eye to confirm they meet the criteria
- [ ] Checked the unique values of the clinical-significance column before choosing filter terms
- [ ] Checked that no variant is counted twice (for example from multiple assemblies)
- [ ] [anything else you checked]

## Results

### Summary

[One or two sentences on what you found, e.g. "After filtering, N variants remain for GENE, of which X% are classified as Pathogenic."]

### Counts

| Category | Count |
|----------|-------|
| [e.g. Variants per clinical significance] | [n] |
| [e.g. Variants per review status] | [n] |
| [e.g. Variants by type (SNV, deletion, ...)] | [n] |

[Optional: add a chart here, e.g. `![Variants by significance](output/significance.png)`]

### Things that surprised me

- [e.g. unexpected category labels]
- [e.g. a high proportion of variants of uncertain significance]
- [e.g. columns with a lot of missing data]

## Limitations

- This is a snapshot of ClinVar on [date]. Classifications are updated as new evidence arrives.
- `variant_summary` holds selected metadata per variant, not the full submission details.
- Condition names are not in this file, only identifiers.
- [Any limitation specific to your filtering choices]
- This is a learning exercise, and nothing here should be used for clinical interpretation.

## What I learned

- [e.g. reading a compressed tab-separated file with pandas]
- [e.g. filtering on several conditions and checking the result at each step]
- [e.g. why category labels in real data are messier than expected]
- [e.g. recording the exact filter so that the result is reproducible]

## Possible next steps

- [e.g. join this table to a list of variants from my own VCF in Weeks 8 to 10]
- [e.g. add a gene-panel filter]
- [e.g. compare against gnomAD allele frequencies]

## References

- ClinVar: https://www.ncbi.nlm.nih.gov/clinvar/
- ClinVar FTP: https://ftp.ncbi.nlm.nih.gov/pub/clinvar/
- pandas documentation: https://pandas.pydata.org/docs/
