from Bio import SeqIO
from Bio.Seq import Seq
import re

infile = "/scratch/Drosophila/dmel-all-chromosome-r6.17.fasta"

for record in SeqIO.parse(infile, "fasta"):
    if re.match("^\d{1}\D*$", record.id):
        dna = record.seq
        rna = dna.transcribe()
        result = re.search('AUG([AUGC]{3})+?(UAA|UAG|UGA)', str(rna))
        orf = result.group()
        protein = Seq(orf).translate()
        print(protein)
