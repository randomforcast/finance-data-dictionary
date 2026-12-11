# Economic Policy Uncertainty indexes (policyuncertainty.com): US and mainland China, monthly; US daily.
# Source : https://www.policyuncertainty.com/
# Files  : media/US_Policy_Uncertainty_Data.xlsx (sheet "Main News Index", newest first)
#          media/China_Mainland_Paper_EPU.xlsx  (sheets "EPU 1949-1978", "EPU 1979-1999", "EPU 2000 onwards")
#          media/All_Daily_Policy_Data.csv       (US daily news index)
# Units  : index normalised to mean 100 over a base period. Not a percentage.
# Keys   : date (month-end; daily: calendar day).
# Terms  : free with attribution; cite Baker, Bloom & Davis (2016 QJE); China: Davis, Liu & Sheng (2019).
# Needs  : install.packages("readxl")

epu_get <- function(name, ext) {
  tmp <- tempfile(fileext = ext)
  download.file(paste0("https://www.policyuncertainty.com/media/", name), tmp, mode = "wb", quiet = TRUE)
  tmp
}
month_end <- function(y, m) as.Date(format(as.Date(sprintf("%d-%02d-01", y, m)) + 31, "%Y-%m-01")) - 1

us <- as.data.frame(readxl::read_excel(epu_get("US_Policy_Uncertainty_Data.xlsx", ".xlsx"), sheet = "Main News Index"))
us <- us[!is.na(suppressWarnings(as.numeric(us$Year))), ]       # drop the "Source: ..." footer
us$date <- month_end(as.integer(us$Year), as.integer(us$Month))
us <- us[order(us$date), c("date", "News_Based_Policy_Uncert_Index")]
tail(us, 3)

f <- epu_get("China_Mainland_Paper_EPU.xlsx", ".xlsx")
sheets <- grep("^EPU", readxl::excel_sheets(f), value = TRUE)
cn <- do.call(rbind, lapply(sheets, function(s) as.data.frame(readxl::read_excel(f, sheet = s, range = readxl::cell_cols("A:C")))))
cn <- cn[!is.na(cn$year), ]
cn$date <- month_end(as.integer(cn$year), as.integer(cn$month))
tail(cn[order(cn$date), c("date", "EPU")], 3)

daily <- read.csv(epu_get("All_Daily_Policy_Data.csv", ".csv"))
daily$date <- as.Date(sprintf("%d-%02d-%02d", daily$year, daily$month, daily$day))
tail(daily[, c("date", "daily_policy_index")], 3)
