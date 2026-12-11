# Loughran-McDonald Master Dictionary and sentiment word lists (Notre Dame SRAF).
# Source : https://sraf.nd.edu/loughranmcdonald-master-dictionary/
# File   : Loughran-McDonald_MasterDictionary_1993-2025.csv on Google Drive (id below; copy the new id
#          from the "CSV Format" link when SRAF posts a new version). The .xlsx copy is the fallback.
# Units  : sentiment columns hold the YEAR a word joined the list; 0 = not in it; negative = removed.
# Use    : tone = (positive - negative) / total words, words upper-cased.
# Terms  : free for academic research; commercial use needs a licence. Cite Loughran & McDonald (2011 JF).
# Needs  : install.packages("readxl")  (only for the .xlsx fallback)

csv_id  <- "1iq2RUf8qGFEAk1g8wQntP3habOnR3fXF"
xlsx_id <- "1P3KtWuDyQT2Eu_VwTU3D2sEeQxR9dWCS"

load_lm <- function() {
  url <- sprintf("https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t", csv_id)
  f <- tempfile(fileext = ".csv")
  download.file(url, f, mode = "wb", quiet = TRUE)
  peek <- function(f) { b <- readBin(f, "raw", 300); rawToChar(b[b != as.raw(0)]) }
  txt <- peek(f)
  uuid <- regmatches(txt, regexpr('name="uuid" value="[^"]+"', txt))
  if (length(uuid)) {  # Drive's "can't scan this file" page: confirm and retry
    download.file(paste0(url, "&uuid=", sub('.*value="([^"]+)"', "\\1", uuid)), f, mode = "wb", quiet = TRUE)
    txt <- peek(f)
  }
  if (grepl("^(\\xef\\xbb\\xbf)?Word,", txt, useBytes = TRUE)) {  # may start with a byte-order mark
    return(read.csv(f, check.names = FALSE, na.strings = "", fileEncoding = "UTF-8-BOM"))
  }
  message("CSV download refused; trying the .xlsx copy")
  x <- tempfile(fileext = ".xlsx")
  download.file(sprintf("https://docs.google.com/spreadsheets/d/%s/export?format=xlsx", xlsx_id), x, mode = "wb", quiet = TRUE)
  if (!identical(readBin(x, "raw", 2), charToRaw("PK"))) stop("Google Drive returned neither file; copy the new ids from the SRAF page.")
  as.data.frame(readxl::read_excel(x))
}

md <- load_lm()
lists <- c("Negative", "Positive", "Uncertainty", "Litigious", "Strong_Modal", "Weak_Modal", "Constraining", "Complexity")
lists <- intersect(lists, names(md))
if (length(lists) < 2) stop("The dictionary has no sentiment columns; the file format has changed.")
words <- lapply(setNames(lists, lists), function(c) toupper(md$Word[!is.na(md[[c]]) & md[[c]] > 0]))
print(sapply(words, length))

tone <- function(text) {
  w <- regmatches(toupper(text), gregexpr("[A-Z]+('[A-Z]+)?", toupper(text)))[[1]]
  pos <- sum(w %in% words$Positive); neg <- sum(w %in% words$Negative)
  c(words = length(w), positive = pos, negative = neg, tone = (pos - neg) / length(w))
}
print(tone("The company reported a loss and faces litigation, but sales growth was strong."))
