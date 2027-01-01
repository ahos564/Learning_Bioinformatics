s = 'tXtwLrnbTdgbmBIcazhlVbx0g17pWjy35E6sFTunLnq4723ZVcnmQlGh7Ka9qhLNmKGypaetusKCvdDX1iVMpssFknnIWkBPgICJ3a4V2TPT8HhsYYz0p47AsNp1H05cxxrcqp6z19q00PDTNCvYtsNQxp3hHxu97HPcxMarvensisGkOCeA6i7Deq8LGv.'
a = 66
b =73
c =166
d =173
print(s[a:b+1]+' '+s[c:d+1])

#Someone else's answer
infile = open('rosalind_ini3.txt')
string1 = infile.readline()
string2 = infile.readline()
string2 = string2.split(' ')
a=int(string2[0])
b=int(string2[1])
c=int(string2[2])
d=int(string2[3])
print(string1[a:b+1], string1[c:d+1])