with open('rosalind_ini4.txt') as infile:
    num = infile.readline().split(' ')
    numone = int(num[0])
    numtwo = int(num[1])
    total = []

    while numone < numtwo+1:
        if numone % 2 == 1:
            total.append(numone)
            numone += 1
        else:
            numone += 1
    print(sum(total))


#Someone else's answer
a = int(num[0])
b = int(num[1])
final = 0
for i in range(a,b+1):
    if i % 2 == 1:
        final = final+i
print(final)