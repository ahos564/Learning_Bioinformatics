# with open('rosalind_subs.txt') as f:
#     file = f.read().strip().split()
#     dna, motif, positions = file[0], file[1], []
#     i=0
#     while i < len(dna):
#         currentposition = dna.find(motif,i)
#         if currentposition == -1:
#             break
#         positions.append(currentposition+1)
#         i = currentposition+1
#     result = ' '.join(str(n) for n in positions)
#     print(result)

with open('rosalind_subs (1).txt') as f:
    file = f.read().strip().split()
    DNA,motif = file[0], file[1]
    position=0
    motifpos = []
    while position <= len(DNA)-len(motif):
        if DNA[position:position+len(motif)] == motif:
            motifpos.append(str(position+1))
            position += 1
        else:
            position += 1
    print(' '.join(motifpos))


