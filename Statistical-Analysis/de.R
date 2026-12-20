#!/usr/bin/env Rscript
# de.R
library(tximport)
library(readr)
library(DESeq2)
library(knitr)
tx2gene <- read.csv("tx2gene.csv")
head(tx2gene)

samples <- read.csv("/scratch/SampleDataFiles/DESeq2/Samples.csv", header=TRUE)
head(samples)

files <- file.path("quant", samples$Sample, "quant.sf")
txi <- tximport(files, type="salmon", tx2gene=tx2gene)

dds <- DESeqDataSetFromTximport(txi, colData = samples,
                                design = ~ Menthol + Vibrio)

## using counts and average transcript length from tximport
dds$Vibrio <- relevel(dds$Vibrio, ref = "Control")
dds$Menthol <- relevel(dds$Menthol, ref = "Control")
keep <- rowSums(counts(dds)) >= 10
dds <- dds[keep,]
dds <- DESeq(dds)

#estimating size factors
#using avgtxlenh from assays, correcting for library size
# final disperson estimates
#fitting model and testing

padj <- .05
minLog2FoldChange <- .5
dfAll <- data.frame()
# Get all DE results except Intercept and flatten into a single file.
for (result in resultsNames(dds)){
    if(result !=  'Intercept'){
        res <- results(dds, alpha=.05, name=result)
        dfRes <- as.data.frame(res)
        dfRes <- subset(subset(dfRes, select=c(log2FoldChange, padj)))
        dfRes$Factor <- result
        dfAll <- rbind(dfAll, dfRes)
    }
}

# subset dfAll to make padj value are less than 0.05
filterAll <- subset(dfAll, padj <0.05)
filterAll <- cbind(rownames(filterAll), data.frame(filterAll, row.names=NULL))
colnames(filterAll)[1] <- "ko"
kable(filterAll)


kable(filterAll)


#load the pathways as table
pathFile <- "/scratch/SampleDataFiles/Annotation/path.txt"
pathways <- read.table(pathFile, sep='\t', header=FALSE)
colnames(pathways) <- c("ko", "pathways")
#load pathway names as table
pathwayNames <- "/scratch/SampleDataFiles/Annotation/ko"
pathway_names <- read.table(pathwayNames, sep="\t", header=FALSE)
colnames(pathway_names) <- c("pathways", "pathway_names")
# Merge pathways and pathways names
mergePaths <- merge(pathways, pathway_names)
# merge it and dfAll
deAnnotated <- merge(mergePaths, filterAll)
kable(deAnnotated)
# write the output
write.csv(deAnnotated, file="deAnnotated.csv")
