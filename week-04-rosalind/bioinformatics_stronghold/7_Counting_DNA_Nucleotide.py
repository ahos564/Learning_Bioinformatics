from collections import Counter
with open('rosalind_dna.txt') as f:
    for letter, counts in sorted(Counter(char for char in f.read() if char.isalpha()).items()):
        print(counts)
#If wanting individual letters, do not need .split()

#Someone else's - goes through string 4 times:
with open('rosalind_dna.txt') as file:
    f = file.read()
    print(f.count('A'),f.count("G"), f.count("C"), f.count("T"))

#goes through string once:
with open('rosalind_dna.txt') as file:
    string = file.read().strip()
    freq = {'A': 0, 'C': 0, 'G': 0, 'T': 0}
    for base in string:
        freq[base] = freq[base] + 1
print(freq['A'], freq['C'], freq['G'], freq['T'], sep='\n')