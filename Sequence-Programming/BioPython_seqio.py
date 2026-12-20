import sys
from Bio import SeqIO
from Bio.SeqRecord import SeqRecord
input_file = sys.argv[1]
output_file = sys.argv[2]
with open(output_file, 'wa') as handle:
    for rec in SeqIO.parse(input_file, 'fasta'):
        handle.write(SeqRecord(id=rec.id, seq=rec.seq.reverse_complement()).format('fasta'))
