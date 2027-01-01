# Week 4: Python for biology with Rosalind

Solutions and notes from Week 4 of a self-directed genomics study plan. The aim was to practise Python on small biological problems: reading and writing sequence data, working with strings, and thinking about how to turn a biological question into code. 
Note: Some of the files contain solutions from other users of Rosalind, these all noted in the comments within the file.

## What I worked through

- Rosalind, Python Village (https://rosalind.info/problems/locations/)
- Rosalind, Bioinformatics Stronghold, the first 13 problems in the order listed
- Biopython Tutorial, sequence objects and file parsing chapters (https://biopython.org/DIST/docs/tutorial/Tutorial.html)

## Problems solved

### Python Village

- [x] INI1 - Installing Python
- [x] INI2 - Variables and Some Arithmetic
- [x] INI3 - Strings and Lists
- [x] INI4 - Conditions and Loops
- [x] INI5 - Working with Files
- [x] INI6 - Dictionaries

### Bioinformatics Stronghold

- [x] DNA - Counting DNA Nucleotides
- [x] RNA - Transcribing DNA into RNA
- [x] REVC - Complementing a Strand of DNA
- [x] FIB - Rabbits and Recurrence Relations
- [x] GC - Computing GC Content
- [x] HAMM - Counting Point Mutations
- [x] IPRB - Mendel's First Law
- [x] PROT - Translating RNA into Protein
- [x] SUBS - Finding a Motif in DNA
- [x] CONS - Consensus and Profile
- [x] FIBD - Mortal Fibonacci Rabbits
- [x] GRPH - Overlap Graphs

## Repo layout

```
week-04-rosalind/
├── README.md
├── python_village/
│   └── [one script per problem]
└── stronghold/
    ├── [dna.py]
    ├── [rna.py]
    └── [one script per problem]
```

Each script is named after its Rosalind problem title.

## How to run

1. Download the dataset for a problem from its Rosalind page.
2. Save it as rosalind_xxx.txt in the same folder as the script.
3. Run: `[python dna.py]`
4. Paste the printed answer into the Rosalind submission box.

Requirements: Python 3.14, Biopython [version, if used].

## Approach

I solved each problem in Python using the example file given on the Rosalind page. Then double checked by submitted with Rosalind-generated data to see if it was correct. Then I compared my solutions with other Rosalind users solutions to see how to make things more efficient.

## Notes on selected problems

Pick two or three problems that taught you something and describe them. For each one:

### [Problem ID and name]
- **What it asks:** [one sentence in your own words]
- **My approach:** [the idea, not the code]
- **What tripped me up:** [e.g. an off-by-one error, newline characters in the input, string versus list handling]
- **What I would do differently:** [optional]

### [Problem ID and name]
- **What it asks:**
- **My approach:**
- **What tripped me up:**

## What I learned

- reading a FASTA-style file and splitting headers from sequences
- how to count characters with a dictionary
- how a codon table can be represented and used for translation
- how to check my answer against the sample dataset before submitting
- the difference between my own code and the Biopython equivalent

## Possible next steps

- try the next Stronghold problems
- rewrite a solution using Biopython and compare
- rewrite more efficient code or to put into Claude to get tips on how to make the code better

## References

- Rosalind: https://rosalind.info/
- Biopython: https://biopython.org/
