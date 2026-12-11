# Kogan-Papanikolaou-Seru-Stoffman (2017 QJE) patent values, extended by the authors.
# Source : https://github.com/KPSS2017/Technological-Innovation-Resource-Allocation-and-Growth-Extended-Data
# File   : KPSS_<YEAR>.zip (~60 MB; one ~270 MB CSV). The script asks the GitHub API for the newest.
# Columns: patent_num, permno, issue_date, filing_date, xi_nominal, xi_real, cites
# Units  : xi_nominal in MILLIONS of nominal USD; xi_real in millions of 1982 USD; cites = forward citations.
# Keys   : permno (CRSP) -> CRSP/CCM; patent_num -> USPTO/PatentsView.
# Terms  : free for research; cite KPSS (2017).
# Needs  : install.packages("jsonlite")

repo <- "KPSS2017/Technological-Innovation-Resource-Allocation-and-Growth-Extended-Data"
api <- tempfile(fileext = ".json")
download.file(sprintf("https://api.github.com/repos/%s/git/trees/HEAD", repo), api, quiet = TRUE)
files <- jsonlite::fromJSON(api)$tree$path
name <- tail(sort(grep("^KPSS_[0-9]{4}\\.zip$", files, value = TRUE)), 1)

options(timeout = 900)
zip <- tempfile(fileext = ".zip")
download.file(sprintf("https://raw.githubusercontent.com/%s/HEAD/%s", repo, name), zip, mode = "wb", quiet = TRUE)
csv <- unzip(zip, exdir = tempdir())[1]
kpss <- read.csv(csv, colClasses = c(patent_num = "character", issue_date = "character",
                                     filing_date = "character"))
to_date <- function(x) if (any(grepl("/", x))) as.Date(x, "%m/%d/%Y") else as.Date(x, "%Y%m%d")
kpss$issue_date  <- to_date(kpss$issue_date)   # stored as YYYYMMDD (the README says mm/dd/yyyy)
kpss$filing_date <- to_date(kpss$filing_date)

# Firm-year totals (the usual firm-level innovation measure)
kpss$year <- as.integer(format(kpss$issue_date, "%Y"))
fy <- aggregate(cbind(xi_nominal, xi_real, cites) ~ permno + year, data = kpss, FUN = sum)
tail(fy)
