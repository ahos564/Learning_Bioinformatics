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

def overlap_graph(FASTA,overlap_length):
    seqs = Parsefasta(FASTA)
    overlap = []
    for ID, sequence in seqs.items():
        for key in seqs.keys():
            if key != ID and sequence[-overlap_length:] == seqs[key][:overlap_length]:
                overlap.append(ID+' '+key)
    return overlap

for item in overlap_graph('rosalind_grph.txt',3):
    print(item)