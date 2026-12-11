# Jensen-Kelly-Pedersen (2023 JF) Global Factor Data: 153 factors, 13 themes, 93 countries.
# Source : https://jkpfactors.com/data  (files at https://data.jkpfactors.com/public/)
# File   : [<region>]_[<theme>]_[<freq>]_[<weight>].zip, one long-format CSV inside:
#          location, name, freq, weighting, direction/n_factors, ..., date, ret
#          region usa, jpn, gbr, chn, ... or world, developed, emerging; theme all_factors or
#          all_themes; freq monthly or daily; weight vw_cap, vw or ew.
# Units  : DECIMAL excess returns in USD (0.0193 = 1.93% per month).
# Keys   : date (month-end) x name.
# Terms  : CC BY-NC 4.0 (non-commercial, attribute). Cite Jensen, Kelly & Pedersen (2023).
# Needs  : base R only.

load_jkp <- function(region = "usa", theme = "all_factors", freq = "monthly", weight = "vw_cap") {
  name <- sprintf("%%5B%s%%5D_%%5B%s%%5D_%%5B%s%%5D_%%5B%s%%5D.zip", region, theme, freq, weight)
  tmp <- tempfile(fileext = ".zip")
  download.file(paste0("https://data.jkpfactors.com/public/", name), tmp, mode = "wb", quiet = TRUE)
  df <- read.csv(unzip(tmp, exdir = tempdir())[1])
  df$date <- as.Date(df$date)
  df
}

jkp <- load_jkp(theme = "all_themes")
wide <- reshape(jkp[, c("date", "name", "ret")], idvar = "date", timevar = "name", direction = "wide")
wide <- wide[order(wide$date), ]          # one column per factor: ret.<name>
tail(wide[, 1:5])
