with open('codon table') as f:
    file = f.read().strip().split()
    codontable = dict(zip(file[0::2],file[1::2]))

with open('rosalind_prot.txt') as f:
    file = f.read().strip()
    prosequnces, i = [], 0
    while i < len(file):
        position = file.find('AUG',i)
        if position == -1:
            break
        proseq = ''
        currentpos = position
        while currentpos < len(file)-2:
            codon = file[currentpos:currentpos+3]
            if codon in codontable and codontable[codon] == 'Stop':
                break
            elif codon in codontable:
                proseq += codontable[codon]
            currentpos += 3
        if proseq:
            prosequnces.append(proseq)
        i = currentpos+3
    print(prosequnces)
    print(len(prosequnces))
