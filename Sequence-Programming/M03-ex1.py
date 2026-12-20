import os

with open('gene-1.nuc', 'r') as infile:
    seq = infile.read()
print(seq)




def complement(nuc):
    nuc = list(nuc)
    for i in range(len(nuc)):
        if nuc[i] == 'A':
            nuc[i] = 'T'
        elif nuc[i] == 'T':
            nuc[i] = 'A'
        elif nuc[i] == 'C':
            nuc[i] = 'G'
        elif nuc[i] == 'G':
            nuc[i] = 'C'
    seq = ''.join(nuc)
    return seq


def reverse_complement(codon):
    rc_codon = ''
    for i in codon:
        rc_codon = complement(i) + rc_codon
    return rc_codon

def reverse_nuc(dna):
    rc_dna = ''
    for i in dna:
        rc_dna = i + rc_dna
    return rc_dna

print(complement(seq))
print(reverse_complement(seq))
print(reverse_nuc(seq))
