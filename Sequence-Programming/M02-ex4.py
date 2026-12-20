def complement(nuc) :
    if nuc in 'Aa': 
        comp = 'T' 
    elif nuc in 'Tt': 
        comp = 'A' 
    elif nuc in 'Cc':
        comp = 'G' 
    elif nuc in 'Gg': 
        comp = 'C' 
    else: 
        comp = nuc 
    return comp 



def reverse_complement(codon):
    rc_codon=''
    for i in codon:
        rc_codon = complement(i) + rc_codon 
    return rc_codon

codon1 = "ATG"
codon2 = "cgc" 
codon3 = "ANG"

print("Reverse complement of", codon1, "is", reverse_complement(codon1))
print("Reverse complement of", codon2, "is", reverse_complement(codon2))
print("Reverse complement of", codon3, "is", reverse_complement(codon3))
