# Gurkaynak-Sack-Wright (2007) US Treasury zero-coupon yield curve, daily (Fed staff).
# Source : https://www.federalreserve.gov/data/nominal-yield-curve.htm  (file ~17 MB)
# Units  : PERCENT. SVENYnn = zero-coupon yield, continuously compounded, nn years;
#          SVENPYnn par yield; SVENFnn instantaneous forward; BETA0..TAU2 Svensson parameters.
# Keys   : date (trading day). NA before a maturity is available.
# Terms  : public staff research product (may be revised without notice). Cite GSW (2007 JME).
# Needs  : base R only.

load_gsw <- function(prefix = "SVENY") {
  tmp <- tempfile(fileext = ".csv")
  download.file("https://www.federalreserve.gov/data/yield-curve-tables/feds200628.csv", tmp, quiet = TRUE)
  lines <- readLines(tmp, warn = FALSE)
  start <- which(startsWith(lines, "Date,"))[1]            # skip the notes block at the top
  df <- read.csv(text = lines[start:length(lines)], na.strings = "NA")
  df$Date <- as.Date(df$Date)
  names(df)[1] <- "date"
  if (is.null(prefix)) df else df[, c("date", grep(paste0("^", prefix, "[0-9]+$"), names(df), value = TRUE))]
}

gsw <- load_gsw()
tail(na.omit(gsw[, c("date", "SVENY01", "SVENY02", "SVENY05", "SVENY10")]))
