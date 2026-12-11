# Hoberg-Phillips Data Library: TNIC-3 text-based industry peers (and FIC industries).
# Source : https://hobergphillips.tuck.dartmouth.edu/industryclass.htm
# Files  : idata/tnic3_data.zip (~150 MB zip, ~680 MB text: year, gvkey1, gvkey2, score)
#          idata/FIC_Data.zip   (~0.9 MB: gvkey, year, icode25 ... icode500)
# Units  : score = cosine similarity of 10-K product descriptions (0-1); only pairs above the
#          TNIC-3 threshold are listed, so a missing pair means "not a peer".
# Keys   : gvkey (Compustat) + fiscal year. Pairs appear in both directions.
# Terms  : free for academic research; cite Hoberg & Phillips (2010 RFS; 2016 JPE).
# Needs  : install.packages("data.table")  (fread reads the 680 MB file quickly)

suppressPackageStartupMessages(library(data.table))
options(timeout = 1800)
hp_get <- function(name) {
  zip <- file.path(tempdir(), name)
  if (!file.exists(zip))
    download.file(paste0("https://hobergphillips.tuck.dartmouth.edu/idata/", name), zip, mode = "wb", quiet = TRUE)
  files <- unzip(zip, exdir = tempdir())
  files[grepl("_data\\.txt$", files, ignore.case = TRUE)][1]
}

tnic <- fread(hp_get("tnic3_data.zip"), sep = "\t")          # year gvkey1 gvkey2 score
tnic2020 <- tnic[year == 2020]
tnic2020[, .N, by = gvkey1][, median(N)]                       # median number of peers

fic <- fread(hp_get("FIC_Data.zip"), sep = "\t")              # gvkey year icode25 ... icode500
head(fic)
