import sys
import re
from Bio import SeqIO

def sliding_window(k, string):
    kmers = []
    for start in range(0, len(string) - k + 1):
        kmers.append(string[start:start + k])
    return kmers


def gc_contents(seq):
    seq = seq.lower()
    gc = 0
    for nuc in seq:
        if nuc in ["g","c"]:
            gc += 1

    return gc/float(len(seq))


def main():
    arg_counts = len(sys.argv) - 1
    if arg_counts < 2:
        raise Exception("This script takes at least two arguments")

    for record in SeqIO.parse(sys.argv[2], "fasta"):
        print(">{}".format(record.description))
        for kmer in sliding_window(int(sys.argv[1], record.seq)):
            print("{}\t{:2f}".format(kmer, gc_contents(kmer)))


if __name__=="__main__":
    main()
