# Jorda-Schularick-Taylor Macrohistory Database: 18 advanced economies, annual, 1870 onwards.
# Source : https://www.macrohistory.net/database/
# File   : JSTdatasetR<release>.xlsx (one sheet, country-year panel); link read from the page.
# Units  : MIXED. Returns (eq_tr, bond_tr, housing_tr, safe_tr, risky_tr, bill_rate, bond_rate) are
#          DECIMALS; stir and ltrate are PERCENT; nominal levels in billions of local currency;
#          cpi an index; crisisJST a 0/1 banking-crisis dummy. Read the documentation PDF.
# Keys   : year x iso (ISO3).
# Terms  : CC BY-NC-SA 4.0. Cite Jorda, Schularick & Taylor (2017) and Jorda et al. (2019 QJE) for returns.
# Needs  : install.packages("readxl")

page <- tempfile(fileext = ".html")
download.file("https://www.macrohistory.net/database/", page, quiet = TRUE)
html <- paste(readLines(page, warn = FALSE), collapse = "\n")
path <- regmatches(html, regexpr("/app/download/[0-9]+/JSTdatasetR[0-9]+\\.xlsx", html))
if (length(path) == 0) stop("JST Excel link not found; the page layout changed")
xlsx <- tempfile(fileext = ".xlsx")
download.file(paste0("https://www.macrohistory.net", path), xlsx, mode = "wb", quiet = TRUE)
jst <- as.data.frame(readxl::read_excel(xlsx, guess_max = 5000))
jst <- jst[order(jst$iso, jst$year), ]
tail(na.omit(jst[jst$iso == "USA", c("year", "eq_tr", "bond_tr", "safe_tr", "stir", "crisisJST")]))
