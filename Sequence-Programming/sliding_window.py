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
    arg_count = len(sys.argv) - 1
    if arg_count < 2:
        raise Exception("This requires 2 arguments")
    kmer_size = int(sys.argv[1])
    seq = sys.argv[2]
    
    kmer_list = sliding_window(kmer_size, seq)
    for i in range(len(kmer_list)):
        print(f"{kmer_list[i]}\t{gc_content(kmer_list[i]):.2f}")
