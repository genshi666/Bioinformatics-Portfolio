from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord
from Bio.Alphabet import generic_dna
from Bio import SeqIO

my_seq = SeqRecord(Seq("aaaatgggggggggggccccgtt",generic_dna),"#12345","","example 1",)
print(my_seq)
SeqIO.write(my_seq, "BioPython_seq.gb", "genbank")
