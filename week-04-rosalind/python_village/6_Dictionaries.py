with open('rosalind_ini6.txt') as f:
    Result ={}
    words = f.read().split()
    for i in words:
        if i in Result:
            Result[i] += 1
        else:
            Result[i] = 1
    for key,value in Result.items():
        print(key, value)

#Someone else's:
from collections import Counter
with open('rosalind_ini6.txt') as f:
    for word, count in Counter(f.read().split()).items():
        print(word, count)

