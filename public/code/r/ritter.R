# Jay Ritter IPO data: IPO-level founding dates/VC/dual-class flags, and monthly IPO volume and underpricing.
# Source : https://site.warrington.ufl.edu/ritter/ipo-data/
# Files  : files/IPO-age.xlsx (one row per US IPO since 1975: offer date, IPO name, Ticker, CUSIP,
#          ADR, VC, Dual, Post-issue shares, Internet, CRSP Perm, Founding, Rollup)
#          files/IPOALL.xlsx  (monthly: avg first-day return %, gross and net IPO counts, % above midpoint)
# Units  : first-day return in PERCENT.
# Keys   : PERMNO, CUSIP (leading zeros restored), ticker at the IPO. "." means missing.
# Terms  : free for research; cite Ritter's IPO data page (and Field & Karpoff 2002 / Loughran & Ritter 2004).
# Needs  : install.packages("readxl")

ritter_get <- function(name) {
  tmp <- tempfile(fileext = ".xlsx")
  download.file(paste0("https://site.warrington.ufl.edu/ritter/files/", name), tmp, mode = "wb", quiet = TRUE)
  tmp
}

ipo <- as.data.frame(suppressMessages(readxl::read_excel(ritter_get("IPO-age.xlsx"), col_types = "text", na = ".")))
ipo <- ipo[, !grepl("^(\\.\\.\\.|Citation)", names(ipo))]
ipo$offer_date <- as.Date(ipo$`offer date`, "%Y%m%d")
short <- grepl("^[0-9]{1,7}$", ipo$CUSIP)                 # Excel dropped the leading zeros
ipo$CUSIP[short] <- formatC(as.integer(ipo$CUSIP[short]), width = 8, flag = "0")
ipo$permno <- suppressWarnings(as.integer(ipo$`CRSP Perm`))
tail(ipo[, c("offer_date", "IPO name", "Ticker", "CUSIP", "VC", "permno", "Founding")], 3)

m <- as.data.frame(suppressMessages(readxl::read_excel(ritter_get("IPOALL.xlsx"), col_names = FALSE, range = readxl::cell_cols("A:F"),
                                      col_types = "text")))
names(m) <- c("month", "yy", "first_day_ret", "n_gross", "n_net", "pct_above_mid")
num <- function(x) suppressWarnings(as.numeric(x))
m <- m[!is.na(num(m$month)) & num(m$month) %in% 1:12 & !is.na(num(m$yy)), ]
m[] <- lapply(m, num)                                   # "na" -> NA
m <- m[rowSums(!is.na(m[, c("first_day_ret", "n_gross", "n_net", "pct_above_mid")])) > 0, ]  # months not filled yet
m$year <- ifelse(m$yy >= 60, 1900 + m$yy, 2000 + m$yy)
tail(m[, c("year", "month", "first_day_ret", "n_gross", "n_net", "pct_above_mid")], 3)
