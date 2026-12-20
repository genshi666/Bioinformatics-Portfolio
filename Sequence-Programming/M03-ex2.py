import sys

with open(sys.argv[1], 'r') as infile: 
    seq = infile.read() 
    if len(seq) < 2:
        print("There is a problem!", file=sys.stderr)
        sys.exit(1)
    else:
        print(seq)
length = len(seq)
print(length)
