# Gilchrist-Zakrajsek credit spread (GZ spread) and excess bond premium (EBP), monthly.
# Source : https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html
# Units  : PERCENTAGE POINTS (gz_spread, ebp); est_prob = probability of recession within 12 months (0-1).
# Keys   : date = first day of the month.
# Terms  : public; cite Gilchrist & Zakrajsek (2012 AER) and Favara et al. (2016 FEDS Notes).
# Needs  : base R only.

tmp <- tempfile(fileext = ".csv")
download.file("https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv", tmp, quiet = TRUE)
ebp <- read.csv(tmp)
ebp$date <- as.Date(ebp$date)
tail(ebp)
