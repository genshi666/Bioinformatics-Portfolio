codon = "ATG"

def complement(nuc): 
    if nuc == 'A':
        comp = 't'
    elif nuc == 'T': 
        comp = 'a' 
    elif nuc == 'C':
        comp = 'g' 
    elif nuc == 'G': 
        comp = 'c' 
    return comp 

def reverse_complement(codon):
    rc_codon = ''
    for i in codon:
        rc_codon = complement(i) + rc_codon 
    return rc_codon

print("Reverse complement of", codon, "is" , reverse_complement(codon))
