#!usr/bin/env bash
#runSpades.sh


/usr/local/programs/SPAdes-3.14.1-Linux/bin/spades.py \
-1 ${HOME}/BINF6308/module10-genshi666/GenomeAssembly/Paired/SRR522244_1.fastq \
-2 ${HOME}/BINF6308/module10-genshi666/GenomeAssembly/Paired/SRR522244_2.fastq \
-0 ${HOME}/BINF6308/module10-genshi666/GenomeAssembly/Rhodo \
--threads 4 \
1>runSpades.log 2>runSpades.err
