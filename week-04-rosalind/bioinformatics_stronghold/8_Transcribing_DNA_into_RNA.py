with open('rosalind_rna.txt') as f:
    rna = ''
    for base in f.read():
        if base == 'A' or base =='C' or base =='G':
            rna +=  base
        elif base == 'T':
            rna += 'U'
    print(rna)

#AI solution:
with open('rosalind_rna.txt') as f:
    rna = f.read().strip().replace('T','U')
    print(rna)

#Someone else's:
print(input('\nPlease enter DNA:').replace('T','U'))