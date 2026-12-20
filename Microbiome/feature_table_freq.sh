#!/usr/bin/env 
# feature_table_freq.sh

qiime feature-table summarize \
    --i-table table.qza \
    --o-visualization table.qzv \
    --m-sample-metadata-file sample-metadata.tsv
