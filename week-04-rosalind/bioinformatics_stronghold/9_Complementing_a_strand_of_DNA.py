translation = str.maketrans('ATGC','TACG')
print(input('Please enter DNA:')[::-1].translate(translation))