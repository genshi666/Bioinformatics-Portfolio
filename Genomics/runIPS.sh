#!/usr/bin/env bash
# runIPS.sh

PATH="/usr/local/programs/jdk-11.0.9/bin/:$PATH"
export PATH

/usr/local/programs/interproscan-5.47-82.0/interproscan.sh \
-i proteins.fasta \
-o proteins.tsv \
-f TSV \
-dp \
-pa \
-cpu 4 \
-goterms
