# Hou-Xue-Zhang q-factors and q5 (global-q.org), monthly.
# Source : https://global-q.org/factors.html
# File   : q5_factors_monthly_<YEAR>.csv. The year in the name changes with each annual release,
#          so the script reads the current link from factors.html.
# Units  : PERCENT per month. R_F = 1-month T-bill, R_MKT market excess, R_ME size, R_IA investment,
#          R_ROE profitability, R_EG expected growth.
# Keys   : date (month-end); merge on month.
# Terms  : free for research; cite Hou, Xue & Zhang (2015 RFS) and Hou, Mo, Xue & Zhang (2021 RF).
# Needs  : base R only.

load_q5 <- function(freq = "monthly") {
  page <- "https://global-q.org/factors.html"
  tmp <- tempfile(fileext = ".html")
  download.file(page, tmp, quiet = TRUE)
  html <- paste(readLines(tmp, warn = FALSE), collapse = "\n")
  m <- regmatches(html, regexpr(sprintf('href="[^"]*q5_factors_%s_[0-9]{4}\\.csv"', freq), html))
  if (length(m) == 0) stop("q5 link not found on factors.html; the page layout changed")
  path <- sub('^href="', "", sub('"$', "", m))
  url <- if (grepl("^https?://", path)) path else paste0("https://global-q.org/", sub("^/", "", path))
  csv <- tempfile(fileext = ".csv")
  download.file(url, csv, quiet = TRUE)
  df <- read.csv(csv)
  first_day <- as.Date(sprintf("%d-%02d-01", df$year, df$month))
  df$date <- as.Date(format(first_day + 31, "%Y-%m-01")) - 1  # month end
  df[, c("date", setdiff(names(df), c("date", "year", "month")))]
}

q5 <- load_q5()
tail(q5)
