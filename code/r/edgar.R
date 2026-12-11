# SEC EDGAR XBRL APIs (data.sec.gov): one accounting item for every filer, plus ticker map.
# Source : https://www.sec.gov/search-filings/edgar-application-programming-interfaces
# Calls  : frames API /api/xbrl/frames/us-gaap/<tag>/<unit>/<period>.json -> one value per company
#          (CY2024Q4I = instant at the end of 2024Q4; CY2024 = annual duration).
#          company_tickers.json -> CIK, ticker, company name.
# Keys   : CIK. Ticker is the CURRENT ticker only; use a CIK-gvkey link to merge with Compustat.
# Terms  : public. The SEC requires a User-Agent with your name and e-mail and < 10 requests/second.
# Needs  : install.packages("jsonlite")

ua <- "Your Name your.email@university.edu"   # <- required by the SEC: put yours
sec_json <- function(url) {
  f <- tempfile(fileext = ".json")
  download.file(url, f, quiet = TRUE, headers = c("User-Agent" = ua))  # headers= needs R >= 4.0
  jsonlite::fromJSON(f)
}

frame <- sec_json("https://data.sec.gov/api/xbrl/frames/us-gaap/Assets/USD/CY2024Q4I.json")
assets <- frame$data
assets$end <- as.Date(assets$end)
names(assets)[names(assets) == "val"] <- "Assets"

tk <- sec_json("https://www.sec.gov/files/company_tickers.json")
tickers <- do.call(rbind, lapply(tk, as.data.frame))
names(tickers)[names(tickers) == "cik_str"] <- "cik"

df <- merge(assets, tickers[, c("cik", "ticker")], by = "cik", all.x = TRUE)
head(df[order(-df$Assets), c("cik", "ticker", "entityName", "end", "Assets")], 10)
