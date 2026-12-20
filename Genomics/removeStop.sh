#!usr/bin/env bash
# removeStop.sh

sed 's/*//' ${HOME}/BINF6308/module08-genshi666/BLAST/Trinity.fasta.transdecoder.pep > output.fasta
head output.fasta -n 5000 > proteins.fasta
