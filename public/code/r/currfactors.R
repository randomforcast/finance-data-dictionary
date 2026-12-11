# Della Corte-Riddiough currency factors (currencyfactors.com): dollar, carry, value, momentum ... monthly since 1976.
# Source : https://www.currencyfactors.com/currency-data
# Files  : "Factors" spreadsheets on Google Drive, before ("gross") and after ("net") transaction costs.
#          Sheets = samples: All, Open, Floating, High, G20, G10.
# Columns: date (YYYYMMDD), DOL, CDOL, CAR, VAL, M1M, M3M, M6M, M1Y, VOL, SKEW, KURT
# Units  : DECIMAL monthly excess returns for a USD investor.
# Terms  : free for academic use; cite Della Corte & Riddiough (2026, Annual Review of Financial Economics).
# Needs  : install.packages("readxl")

ids <- c(gross = "1jYjBxKLlHSK6XHb44gTt0A-N9duZVHEb", net = "1bb90-kAe7BPTYovw-KoNJTgMu4FAPZ0_")
xlsx <- tempfile(fileext = ".xlsx")
download.file(sprintf("https://docs.google.com/spreadsheets/d/%s/export?format=xlsx", ids[["gross"]]),
              xlsx, mode = "wb", quiet = TRUE)
fx <- as.data.frame(readxl::read_excel(xlsx, sheet = "All"))
fx$date <- as.Date(as.character(fx$date), "%Y%m%d")
tail(na.omit(fx))
round(colMeans(fx[-1], na.rm = TRUE) * 12, 4)   # annualised mean excess returns
