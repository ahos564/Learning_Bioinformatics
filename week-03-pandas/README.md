# Week 3: Filtering and summarising ClinVar variants with pandas

Loads the ClinVar `variant_summary` table with pandas: *ClinVar.ipynb* is a jupyter notebook outlining the workflow.
*Epi_Genes_Sorted_By_Chromosome* filters for entries with epilepsy-related phenotype sorted in order of chromosome, 
*epilepsy_Genes* all phenotypes with epilepsy, *Gene_Count* describes how many variant entries there are per gene,
*Top_5_Epi_Genes* includes 5 genes with the most entries when filtered for epilepsy-related phenotype,
and lastly, *filtered_variant_summaries* is an excel spreasheet containing all filtered tables.

Part of a self-directed genomics study plan. The goal this week was to practise loading, filtering, and summarising a real variant table, and to document the process so it can be reproduced.

## Data

| Item | Detail |
|------|--------|
| Source | ClinVar `variant_summary.txt.gz` |
| URL | https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/variant_summary.txt.gz |
| Download date | 25/12/2026 |
| Genome assembly used | GRCh38 and GRCh37 |

ClinVar refreshes this file monthly, so results will change over time. The downloaded file is **not** included in this repo because of its size. To reproduce the analysis, download it from the URL above and place it in `data/`.

## Repo layout

```
week-03-pandas/
├── README.md
├── data/
│   └── variant_summary.txt.gz	# Original compressed data (currently file is too big)
├── ClinVar.ipynb   # your analysis file
└── output/
    ├── Epi_Genes_Sorted_By_Chromosome   # filtered by epilepsy phenotype and sorted by chromosome
    ├── Epilepsy_Genes 	# filtered for epilepsy-related phenotype
    ├── Gene_Count	# Count of how many entries per gene
    ├── Top_5_Epi_Genes	# Epilepsy-related genes with 5 highest numbers of entry
    └── filtered_variant_summaries    # excel file with all data consolidated
```

## How to run

1. Download the file (see Data) into `data/`.
2. Install requirements: Python 3.14, pandas 3.1.
3. Run: `jupyter notebook`

## Method

### Filtering criteria

| Step | Criterion | Reason | Rows remaining |
|------|-----------|--------|----------------|
| 0 | Full file as downloaded | Starting point | 9,370,836 |
| 1 | Values counts for GeneSymbol | Check most entered genes | 42,978 |
| 2 | Groupby Cytogenetic and check value counts for Genesymbol, remove '-' | Check value counts by cytogenetic location | 49,297 |
| 3 | PhenotypeList contains epilepsy | Most familiar with epilepsy, narorw down table | 15,883 |
| 4 | Value counts for GeneSymbol filtered for epilepsy | See top 5 most entered genes for epilepsy | 8,477 |
| 5 | Sort by pathogenicity, only used a filtered  list* | Lots of formatting for pathogenicity, for simplicity | 9,370,836 |
| 6 | Sort by chromosome, remove na | Remove na due to lack of information | 15,864 | 
	*Note: list contains 'Pathogenic', 'Pathogenic/Likely Pathogenic', 'Likely Pathogenic', 'Uncertain Significance', Likely benign', 'Benign/Likely Benign', 'Benign'.

### Decisions I had to make

Note the judgement calls, because they change the numbers:

- **Combined categories.** How did you treat labels such as "Pathogenic/Likely pathogenic" or "Pathogenic; risk factor"? Removed most for simplicity's sake. This dignificantly reduced the data and will not be comprehensive by any means.
- **Conflicting interpretations.** Were these included or excluded? Conflicting interpretations were mostly removed due to the ambiguity and clarity of data. May result in results skewed towards entries with simpler information. 
- **Review status.** Did you filter on it? ClinVar entries range from a single submitter with no criteria to expert panel review. Not familiar with the review status so did not consider
- **Missing values.** How did you handle rows with blank values in the columns you filtered on? Removed

### Sanity checks

- [ ] Row counts before and after each step make sense
- [ ] Looked at a sample of rows by eye to confirm they meet the criteria
- [ ] Checked the unique values of the clinical-significance column before choosing filter terms
- [ ] Checked the unique values of Chromosome and ClinicalSignificance that were not included in the sort list to make sure I had what I wanted

### Results
Top 5 genes with the most entries were: TTN, BRCA2, ATM, NF1, APC, 1st to 5th respectively. After filtering for entries that included epilepsy in it's phenotype list, there were 15,883 remaining compared to the 9,370,836 in total. Of the epilepsy phenotypes, there were 8,477 genes entered and the top 5 genes were CANA1H, NPRL3, CNTN2, SLC6A1, PIGQ; most to least respectively. 

### Summary

When filtered for epilepsy, the most common genes entered into the ClinVar database changed siginificantly compared to the top genes without any filter. 

### Counts

### Things that surprised me

- messy data due to multiple ways data was entered - makes process more difficult
- lot of double ups due to different human genome assembly

## Limitations

- This is a snapshot of ClinVar on 25/12/2026. Classifications are updated as new evidence arrives.
- `variant_summary` holds selected metadata per variant, not the full submission details.
- Condition names are not in this file, only identifiers.
- This is a learning exercise, and nothing here should be used for clinical interpretation.

## What I learned

- reading a compressed tab-separated file with pandas
- filtering on several conditions and checking the result at each step
- why category labels in real data are messier than expected
- sorting with self-made list order
- recording the exact filter so that the result is reproducible
- starting with a question (even as a practice) would have narrowed down my focus

## Possible next steps

- add a gene-panel filter
- compare against gnomAD allele frequencies

## References

- ClinVar: https://www.ncbi.nlm.nih.gov/clinvar/
- ClinVar FTP: https://ftp.ncbi.nlm.nih.gov/pub/clinvar/
- pandas documentation: https://pandas.pydata.org/docs/
