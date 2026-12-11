# Welch-Goyal equity-premium predictors (Goyal, Welch & Zafirov 2024 update), monthly.
# Source : https://sites.google.com/view/agoyal145 ("All data up to 2025 ... in excel format")
# File   : Data2025.xlsx on Google Drive (id below; it changes when a new year is posted, so copy the
#          new id from the "excel format" link). Sheets: ReadMe, Monthly (yyyymm), Quarterly, Annual.
# Units  : rates and returns are DECIMALS; see the ReadMe sheet for ratio definitions and samples.
# Keys   : date (month-end).
# Terms  : free for research; cite Welch & Goyal (2008 RFS) and Goyal, Welch & Zafirov (2024 RFS).
# Needs  : install.packages("readxl")

file_id <- "17mw_IpaiLFDrGnrPRQ2o1ugV5nJsZuD1"
xlsx <- tempfile(fileext = ".xlsx")
download.file(sprintf("https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t", file_id),
              xlsx, mode = "wb", quiet = TRUE)
if (!identical(readBin(xlsx, "raw", 2), charToRaw("PK"))) stop("Google Drive did not return the Excel file; check file_id")
gw <- as.data.frame(readxl::read_excel(xlsx, sheet = "Monthly", na = c("", "NaN", "NA")))
gw <- gw[!is.na(gw$yyyymm), ]
d1 <- as.Date(paste0(gw$yyyymm, "01"), "%Y%m%d")
gw$date <- as.Date(format(d1 + 31, "%Y-%m-01")) - 1
gw$eqprem <- gw$ret - gw$Rfree
tail(na.omit(gw[, c("date", "ret", "Rfree", "eqprem", "d/p", "tbl", "infl")]))
