# Robert Stambaugh's data: Pastor-Stambaugh liquidity factor and Stambaugh-Yuan mispricing factors.
# Source : https://fnce.wharton.upenn.edu/profile/stambaug/  (Data tab)
# Files  : liq_data_<start>_<end>.txt (Pastor & Stambaugh 2003; name changes yearly, read from the page)
#          M4.csv (Stambaugh & Yuan 2017: MKTRF, SMB, MGMT, PERF, RF; ends 2016-12)
# Units  : DECIMAL monthly. Liquidity file: aggregate liquidity level, innovations, traded factor; -99 = missing.
# Keys   : date (month-end).
# Terms  : free for research; cite Pastor & Stambaugh (2003 JPE) and Stambaugh & Yuan (2017 RFS).
# Needs  : base R only.

files <- "https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/"
month_end <- function(yyyymm) { d <- as.Date(paste0(yyyymm, "01"), "%Y%m%d"); as.Date(format(d + 31, "%Y-%m-01")) - 1 }

page <- tempfile(fileext = ".html")
download.file("https://fnce.wharton.upenn.edu/profile/stambaug/", page, quiet = TRUE)
html <- paste(readLines(page, warn = FALSE), collapse = "\n")
url <- regmatches(html, regexpr("https?://[^\"']+/liq_data_[0-9]{4}_[0-9]{4}\\.txt", html))
if (length(url) == 0) url <- paste0(files, "liq_data_1962_2025.txt")
txt <- tempfile(fileext = ".txt")
download.file(url, txt, quiet = TRUE)
lines <- grep("^\\s*[0-9]{6}\\s", readLines(txt, warn = FALSE), value = TRUE)   # skip % comment lines
liq <- read.table(text = lines)
names(liq) <- c("yyyymm", "agg_liq", "innov_liq", "traded_liq")[seq_len(ncol(liq))]
liq[liq == -99] <- NA
liq$date <- month_end(liq$yyyymm)
tail(liq)

csv <- tempfile(fileext = ".csv")
download.file(paste0(files, "M4.csv"), csv, quiet = TRUE)
m4 <- read.csv(csv)
m4$date <- month_end(m4$YYYYMM)
tail(m4, 3)
