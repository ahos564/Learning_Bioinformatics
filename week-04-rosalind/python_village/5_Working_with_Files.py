with open('rosalind_ini5.txt') as infile:
    Result=''
    for line in infile:
        Result = Result + infile.readline()
    print(Result)

#Someone else's
with open('rosalind_ini5.txt') as infile:
    print(''.join(infile.readlines()[1::2]))