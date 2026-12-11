# AQR data sets: QMJ, BAB, HML Devil, UMD, market and RF by country, monthly.
# Source : https://www.aqr.com/Insights/Datasets
# File   : Quality-Minus-Junk-Factors-Monthly.xlsx. Other AQR files (Betting-Against-Beta-Equity-
#          Factors-Monthly.xlsx, The-Devil-in-HMLs-Details-Factors-Monthly.xlsx, ...) share the layout:
#          one sheet per factor, notes on top, then a header row starting with "DATE".
# Units  : DECIMAL monthly returns in USD.
# Keys   : date (month-end) x country column (AUS ... USA, Global, Europe, North America, Pacific).
# Terms  : free for research; see the AQR page. Cite Asness, Frazzini & Pedersen (2019) for QMJ,
#          Frazzini & Pedersen (2014) for BAB. AQR revises history; save the file.
# Needs  : install.packages("readxl")

load_aqr <- function(file = "Quality-Minus-Junk-Factors-Monthly.xlsx", sheet = "QMJ Factors") {
  tmp <- tempfile(fileext = ".xlsx")
  download.file(paste0("https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/", file),
                tmp, mode = "wb", quiet = TRUE)
  raw <- as.data.frame(suppressMessages(readxl::read_excel(tmp, sheet = sheet, col_names = FALSE, col_types = "text")))
  hdr <- which(toupper(trimws(raw[[1]])) == "DATE")[1]
  df <- raw[(hdr + 1):nrow(raw), ]
  names(df) <- trimws(as.character(raw[hdr, ]))
  df <- df[, !is.na(names(df)) & names(df) != ""]
  d <- df$DATE
  date <- as.Date(d, "%m/%d/%Y")                                   # text dates, e.g. 07/31/1957
  xl <- is.na(date) & grepl("^[0-9]+(\\.0+)?$", d)                  # or Excel serial numbers
  date[xl] <- as.Date(as.numeric(d[xl]), origin = "1899-12-30")
  df$DATE <- NULL
  df[] <- lapply(df, function(x) suppressWarnings(as.numeric(x)))
  out <- data.frame(date = date, df, check.names = FALSE)
  out[!is.na(out$date) & rowSums(!is.na(out[-1])) > 0, ]
}

qmj <- load_aqr()
tail(qmj[, c("date", "USA", "Global")])
