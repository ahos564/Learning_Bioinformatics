with open('rosalind_hamm.txt') as f:
    sequences = f.read().strip().split()
    seq1, seq2 = sequences[0], sequences[1]
    mismatchCounter = 0

    for position in range(len(seq1)):
        if seq1[position] != seq2[position]:
            mismatchCounter += 1
    print(mismatchCounter)
