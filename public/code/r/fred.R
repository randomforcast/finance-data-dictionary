# FRED (St. Louis Fed): download any set of series as one table, no API key.
# Source : https://fred.stlouisfed.org/  (CSV endpoint behind each graph's "Download" button)
# Units  : as published for each series (DGS10, BAA10Y, UNRATE in percent; CPIAUCSL an index).
# Keys   : date. Monthly series fall on the 1st of the month; missing values become NA.
# Vintage: latest revised values. For as-first-published data use ALFRED.
# Terms  : most series are public domain; some carry third-party copyright (see the series page).
# Needs  : base R only.

load_fred <- function(series, start = NULL) {
  url <- paste0("https://fred.stlouisfed.org/graph/fredgraph.csv?id=", paste(series, collapse = ","))
  tmp <- tempfile(fileext = ".csv")
  download.file(url, tmp, quiet = TRUE)
  df <- read.csv(tmp, na.strings = c(".", ""))
  names(df)[1] <- "date"                       # "observation_date" (older files: "DATE")
  df$date <- as.Date(df$date)
  if (!is.null(start)) df <- df[df$date >= as.Date(start), ]
  df
}

fred <- load_fred(c("BAA10Y", "DGS10", "UNRATE", "CPIAUCSL"), start = "2000-01-01")
tail(fred[rowSums(!is.na(fred[-1])) > 0, ])
