from Bio import SeqIO
import itertools

leftReads = SeqIO.parse("/scratch/AiptasiaMiSeq/fastq/Aip02.R1.fastq", "fastq")
rightReads = SeqIO.parse("/scratch/AiptasiaMiSeq/fastq/Aip02.R2.fastq", "fastq")

output = []

for left, right in zip(leftReads, rightReads):
    output.append(left)
    output.append(right)

SeqIO.write(output, "interleaved.fasta", "fasta")
