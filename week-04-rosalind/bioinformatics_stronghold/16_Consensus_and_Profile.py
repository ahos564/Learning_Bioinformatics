def Parsefasta(file):
    with open(file) as f:
        seqs={}     #Initialise dictionary: store names as keys and DNA seq as values
        for line in f:  #loops through each line
            line=line.rstrip()      #remove trailing whitespaces or newline characters '\n'
            if line[0]=='>':        #if the first character in the line is '>' which indicates a header.
                words = line.split()  #splits the header into a list of words in case there's a description
                name = words[0][1:]   #extracts the identifier (removes '>'). '[0]' selects first word in
                                    #header and '[1:]' slices off the first character.
                seqs[name]=''       #adds the identifier as a key and initialises an empty string as it's value.
            else:                   #If the line is not a header:
                seqs[name] = seqs[name] + line #concatenates sequence data to corresponding key in seqs
                                                #can also do: seqs[name] += line
        return(seqs)

fasta = Parsefasta('rosalind_cons.txt')

seq_list = []
for seq in fasta.values():
    seq_list.append(list(seq))
seq_len = len(seq_list[0])
profile_matrix = {'A':[0]*seq_len,'C':[0]*seq_len,'G':[0]*seq_len,'T':[0]*seq_len}

for sequence in seq_list:
    i = 0
    for base in sequence:
        profile_matrix[base][i] += 1
        i += 1
consensus = []
for i in range(seq_len):
    key = max(profile_matrix, key= lambda k:profile_matrix[k][i])
    consensus.append(key)
print(f'{''.join(consensus)}\n'
      f'A: {' '.join(map(str,profile_matrix.get('A')))}\n'
      f'C: {' '.join(map(str,profile_matrix.get('C')))}\n'
      f'G: {' '.join(map(str,profile_matrix.get('G')))}\n'
      f'T: {' '.join(map(str,profile_matrix.get('T')))}\n'
      )
