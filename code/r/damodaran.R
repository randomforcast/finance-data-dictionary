# Aswath Damodaran's industry data (NYU Stern): betas, cost of capital, margins ... by industry, US.
# Source : https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html
# File   : pc/datasets/betas.xls (sheet "Industry Averages"). wacc.xls, margin.xls, pbvdata.xls ... share
#          the layout (notes on top, header row "Industry Name", then ~95 industries and "Total Market").
# Units  : ratios as DECIMALS. Updated every January; past years in the site's archive.
# Keys   : Damodaran's own industry names (not SIC/NAICS/GICS).
# Terms  : free; cite Damodaran Online and the data year.
# Needs  : install.packages("readxl")

load_damodaran <- function(file = "betas.xls", sheet = "Industry Averages") {
  tmp <- tempfile(fileext = sub(".*(\\.xlsx?)$", "\\1", file))
  download.file(paste0("https://pages.stern.nyu.edu/~adamodar/pc/datasets/", file), tmp, mode = "wb", quiet = TRUE)
  raw <- as.data.frame(suppressMessages(readxl::read_excel(tmp, sheet = sheet, col_names = FALSE, col_types = "text")))
  hdr <- which(trimws(raw[[1]]) == "Industry Name")[1]
  df <- raw[(hdr + 1):nrow(raw), ]
  names(df) <- trimws(as.character(raw[hdr, ]))
  df <- df[!is.na(df$`Industry Name`), !is.na(names(df))]
  df[-1] <- lapply(df[-1], function(v) suppressWarnings(as.numeric(v)))
  df
}

betas <- load_damodaran()
head(betas)
betas[grepl("^Total Market", betas$`Industry Name`), ]
