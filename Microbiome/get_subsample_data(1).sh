#!/usr/bin/env bash

# get sample data

qiime demux subsample-paired \
    --i-sequences demux-full.qza \
    --p-fraction 0.3 \
    --o-subsampled-sequences demux-subsample.qza

qiime demux summarize \
    --i-data demux-subsample.qza \
    --o-visualization demux-subsample.qzv
