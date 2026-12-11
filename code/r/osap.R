# Open Source Asset Pricing (Chen & Zimmermann): long-short returns of ~200 published predictors, monthly.
# Source : https://www.openassetpricing.com/data/ -> Hugging Face dataset OpenSourceAP/CrossSection
# File   : Portfolios/Full Sets OP/PredictorLSretWide.parquet (~1.4 MB, one column per predictor).
#          Pin a release branch (e.g. "Data-Release-2026.10") instead of "main" for reproducibility.
#          Official helper package: install.packages("OpenSourceAP.DownloadR").
# Units  : PERCENT per month.
# Keys   : date (month-end); signal names as in SignalDoc.csv (Acronym).
# Terms  : free for research; cite Chen & Zimmermann (2022, Critical Finance Review).
# Needs  : install.packages("arrow")

rev <- "main"
hf <- sprintf("https://huggingface.co/datasets/OpenSourceAP/CrossSection/resolve/%s/", rev)
pq <- tempfile(fileext = ".parquet")
download.file(paste0(hf, "Portfolios/Full%20Sets%20OP/PredictorLSretWide.parquet"), pq, mode = "wb", quiet = TRUE)
ls <- as.data.frame(arrow::read_parquet(pq))
d <- as.Date(ls$date)                                   # file dates are the last trading day
ls$date <- as.Date(format(as.Date(format(d, "%Y-%m-01")) + 32, "%Y-%m-01")) - 1   # -> calendar month-end
dim(ls)
tail(na.omit(ls[, c("date", "BM", "Mom12m", "AssetGrowth")]))

doc <- tempfile(fileext = ".csv")
download.file(paste0(hf, "SignalDoc.csv"), doc, quiet = TRUE)
head(read.csv(doc)[, c("Acronym", "LongDescription")])
