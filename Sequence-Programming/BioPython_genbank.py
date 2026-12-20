from Bio import SeqIO
from Bio import Entrez
Entrez.email = "your.email@example.org"


handle = Entrez.efetch(
        db="nucleotide",
        rettype="gb",
        retmode="text",
        id="515056")
record = SeqIO.read(handle, "gb")
handle.close()
print(record.seq)
print(record.features[0])


handle = Entrez.efetch(
        db="nucleotide",
        rettype="gb",
        retmode="text",
        id="J01637.1")
record = SeqIO.read(handle, "gb")
handle.close()
print(record.seq)
print(record.features[0])
