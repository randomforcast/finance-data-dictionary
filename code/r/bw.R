# Baker-Wurgler investor sentiment index (Jeffrey Wurgler's data page), monthly.
# Source : https://pages.stern.nyu.edu/~jwurgler/main.htm
# File   : data/SENTIMENT.xlsx (sheet "DATA"; notes in "README")
# Columns: yearmo (YYYYMM), SENT, SENT_ORTH (orthogonalised to macro variables), components pdnd,
#          ripo (%), nipo, cefd (%), s, plus macro series.
# Units  : SENT and SENT_ORTH are standardised indexes (mean 0, sd 1 over the construction sample).
# Keys   : date (month-end).
# Terms  : free for research; cite Baker & Wurgler (2006 JF; 2007 JEP). The history is re-estimated at
#          each yearly update, so save the file.
# Needs  : install.packages("readxl")

tmp <- tempfile(fileext = ".xlsx")
download.file("https://pages.stern.nyu.edu/~jwurgler/data/SENTIMENT.xlsx", tmp, mode = "wb", quiet = TRUE)
bw <- as.data.frame(readxl::read_excel(tmp, sheet = "DATA"))
bw <- bw[!is.na(suppressWarnings(as.numeric(bw$yearmo))), ]
first_day <- as.Date(paste0(bw$yearmo, "01"), "%Y%m%d")
bw$date <- as.Date(format(first_day + 31, "%Y-%m-01")) - 1   # month end
tail(bw[!is.na(bw$SENT), c("date", "SENT", "SENT_ORTH")])
