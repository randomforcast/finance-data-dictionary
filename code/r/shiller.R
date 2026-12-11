# Robert Shiller's US stock market data: S&P price, dividends, earnings, CPI, CAPE, since 1871.
# Source : https://shillerdata.com/  (file ie_data.xls, sheet "Data"; link read from the page)
# Units  : P = S&P Composite (monthly average of daily closes); D, E = 12-month dividends/earnings;
#          GS10 in PERCENT; CAPE = real price / 10-year average real earnings. "Real" series are in
#          today's dollars, so they all change each month as the CPI base moves.
# Keys   : date (month-end). Months are stored as 1871.01 ... 1871.1 (= October) ... 1871.12.
# Terms  : free; cite Shiller (2015) Irrational Exuberance, 3rd ed. Recent months are preliminary.
# Needs  : install.packages("readxl")

page <- tempfile(fileext = ".html")
download.file("https://shillerdata.com/", page, quiet = TRUE)
html <- paste(readLines(page, warn = FALSE), collapse = "\n")
link <- regmatches(html, regexpr("//img1\\.wsimg\\.com/[^\"' ]*?ie_data\\.xls[^\"' ]*", html))
if (length(link) == 0) stop("ie_data.xls link not found; the page layout changed")
xls <- tempfile(fileext = ".xls")
download.file(paste0("https:", sub("^https:", "", link)), xls, mode = "wb", quiet = TRUE)

raw <- as.data.frame(suppressMessages(readxl::read_excel(xls, sheet = "Data", col_names = FALSE, col_types = "text")))
hdr <- which(trimws(raw[[1]]) == "Date")[1]
sh <- raw[(hdr + 1):nrow(raw), ]
names(sh) <- make.unique(ifelse(is.na(raw[hdr, ]), "blank", gsub("\\s+", " ", trimws(as.character(raw[hdr, ])))))
x <- suppressWarnings(as.numeric(sh$Date))
sh <- sh[!is.na(x), ]; x <- x[!is.na(x)]
month <- round((x - floor(x)) * 100)                           # 1871.1 -> 10
d1 <- as.Date(sprintf("%d-%02d-01", as.integer(floor(x)), as.integer(month)))
sh$date <- as.Date(format(d1 + 31, "%Y-%m-01")) - 1
keep <- setdiff(names(sh), c("Date", grep("^blank", names(sh), value = TRUE)))
sh[setdiff(keep, "date")] <- lapply(sh[setdiff(keep, "date")], function(v) suppressWarnings(as.numeric(v)))
sh <- sh[, c("date", setdiff(keep, "date"))]
tail(sh[, c("date", "P", "D", "E", "CPI", "CAPE")])
