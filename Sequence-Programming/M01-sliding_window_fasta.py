#!/usr/bin/env python3
#sliding_window_fasta.py


import sys
from Bio import SeqIO


def sliding_window(kmer_size, seq):
    count = len(seq) - kmer_size + 1
    pos = 0
    list_kmer = []
    while pos < count:
        kmer = seq[pos: pos + kmer_size]
        list_kmer.append(kmer)
    return list_kmer


def gc_content(seq):
    seq = seq.lower()
    gc = 0
    for nuc in seq:
        if nuc in ['g', 'c']:
            gc += 1
    return gc/len(seq)


if __name__ == "__main__":
    fasta_record = SeqIO.parse(sys.argv[2], 'fasta')
    for record in fasta_record:
        kmer_size = int(sys.argv[1])
        seq = record.seq
        kmer_list = sliding_window(kmer_size, seq)
        for kmer in kmer_list:
            gc = gc_content(kmer)
            print("{}\t{:.2f}".format(kmer, gc))
