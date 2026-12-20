#!usr/bin/env bash
#runQuast.sh


python /usr/bin/quast.py \
--scaffolds \
--output-dir ${HOME}/BINF6308/mosule10-genshi666/GenmomeAssembly/quast_output \
--threads 4 \
--gene -finding \
-R /data/METHODS/Fall/Module10/GCF_000012905.2_ASM1290v2_genomic.fna \
Rhodo/scaffolds.fasta \
