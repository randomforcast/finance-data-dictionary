# Kenneth R. French Data Library: Fama-French 5 factors (2x3) + momentum, monthly.
# Source : https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
# Units  : PERCENT per month (1.23 = 1.23%). Divide by 100 for decimal returns.
# Keys   : date (month-end). No firm identifiers; merge on month.
# Terms  : free; cite Fama & French (1993, 2015) and Carhart (1997). History is revised as
#          CRSP/Compustat change, so save the file and note the download date.
# Needs  : base R only.

read_french_zip <- function(name) {
  url <- paste0("https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/", name)
  tmp <- tempfile(fileext = ".zip")
  download.file(url, tmp, mode = "wb", quiet = TRUE)
  csv <- unzip(tmp, exdir = tempdir())[1]
  lines <- readLines(csv, warn = FALSE, encoding = "latin1")
  start <- which(startsWith(trimws(lines), ","))[1]          # header row ",Mkt-RF,SMB,..."
  body <- lines[(start + 1):length(lines)]
  first <- trimws(sub(",.*", "", body))
  end <- which(!grepl("^[0-9]+$", first))[1]                 # blank line or "Annual Factors"
  if (!is.na(end)) body <- body[seq_len(end - 1)]
  df <- read.csv(text = c(lines[start], body), check.names = FALSE, strip.white = TRUE)
  names(df) <- trimws(names(df)); names(df)[1] <- "date"
  d <- trimws(as.character(df$date))
  df$date <- if (nchar(d[1]) == 6) {
    first_day <- as.Date(paste0(d, "01"), "%Y%m%d")           # month-end date
    as.Date(format(first_day + 31, "%Y-%m-01")) - 1
  } else as.Date(d, "%Y%m%d")
  df[df == -99.99] <- NA                                     # French's missing-value code
  df
}

load_ff5_mom <- function(daily = FALSE) {
  sfx <- if (daily) "_daily_CSV.zip" else "_CSV.zip"
  ff5 <- read_french_zip(paste0("F-F_Research_Data_5_Factors_2x3", sfx))
  mom <- read_french_zip(paste0("F-F_Momentum_Factor", sfx))
  names(mom)[2] <- "Mom"
  merge(ff5, mom, by = "date", all.x = TRUE)                 # Mkt-RF SMB HML RMW CMA RF Mom (%)
}

ff <- load_ff5_mom()
tail(ff)
