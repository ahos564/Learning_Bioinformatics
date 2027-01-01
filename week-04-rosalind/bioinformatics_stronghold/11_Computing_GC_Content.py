#Calculating GC content:
from os.path import split


def GCContent(DNAstring):
    if DNAstring.startswith('>'):
        return 0
    elif not DNAstring:
        return 0
    freqA = DNAstring.upper().count('A')
    freqC = DNAstring.upper().count('C')
    freqG = DNAstring.upper().count('G')
    freqT = DNAstring.upper().count('T')
    # Used to test what was the issue
    # print(DNAstring)
    # print(freqA,freqC, freqG,freqT, freqA+freqC+freqG+freqT)
    return ((freqC+freqG)/(freqA+freqC+freqG+freqT))*100


with open('rosalind_gc.txt') as f:
    highestGCid = ''
    highestGC = 0
    currentid = ''
    currentseq = []
    for line in f:
        line = line.strip()
        if line.startswith('>'):
            checkgc = ''.join(currentseq)
            GC1 = GCContent(checkgc)
            if GC1 > highestGC:
                highestGCid = currentid
                highestGC = GC1
            checkgc = ''
            currentseq = []
            currentid = line[1:]
        else:
            currentseq.append(line)
    checkgc = ''.join(currentseq)
    GC1 = GCContent(checkgc)
    if GC1 > highestGC:
        highestGCid = currentid
        highestGC = GC1
    print(highestGCid, highestGC,sep='\n')

#By Gemini
with open('rosalind_gc.txt') as f:
    # Read the file and split by '>' to get individual FASTA records - consolidates each ID and sequence into indiviudal items in a list.
    records = f.read().strip().split('>')
    print(records)

highest_id = ""
highest_gc = 0.0
for record in records:
    if not record.strip():  #checks for empty items in list, if it's empty continue to the next item.
        continue

    # The first line is the ID, the rest are sequence lines combined
    lines = record.splitlines()         #Takes each item in the list (each item consists of ID&seq), makes a new list separating ID, then rest of seq as items.
    seq_id = lines[0].strip()           #Takes the first item in the list and stores as the ID
    seq = "".join(lines[1:]).upper()    #Takes rest of items in list and combines to store as sequence

    # Calculate GC content
    if len(seq) > 0:
        gc_count = seq.count('C') + seq.count('G')
        gc_content = (gc_count / len(seq)) * 100

        # Track the highest GC content
        if gc_content > highest_gc:
            highest_gc = gc_content
            highest_id = seq_id

# Print the ID and GC percentage formatted correctly
print(highest_id)
print(highest_gc)
