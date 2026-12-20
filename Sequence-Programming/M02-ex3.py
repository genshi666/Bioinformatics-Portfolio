gene_seq = "TTGAGTAGACGAAGAGGTGTCATGTCAAATCAATTTAAAGAAGAGCTTGCAAAAGAGCTAGGCTTTCA"

met_codon = "ATG"
if gene_seq.startswith("ATG"):  
    print("Does gene sequence starts with a Met codon?", "Yes")
    print("Does the gene sequence have a frame 1 Met codon?", "Yes")
else:
    print("Does gene sequence start with a Met codon?", "No")
    print("Does the gene sequence have a frame 1 Met codon?", "No")

nucleotides_count = len(gene_seq)
Aminoacids_count = nucleotides_count // 3
print("How many nucleotides in the gene sequence?", nucleotides_count)
print("How many amino-acids in the protein translated from this gene?", Aminoacids_count)

C_count = gene_seq.count('C')
G_count = gene_seq.count('G')
GC_content = (C_count + G_count) / nucleotides_count
print("What is the GC content of the gene sequence?", GC_content)
