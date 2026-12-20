#!/usr/bin/env bash
# demux.sh

qiime demux emp-paired \
    --m-barcodes-file sample-metadata.tsv \
    --m-barcodes-column barcode-sequence \
    --p-rev-comp-mapping-barcodes \
    --i-seqs emp-paired-end-sequences.qza \
    --o-per-sample-sequences demux-full.qza \
    --o-error-correction-details demux-details.qza
