# Loughran-McDonald Master Dictionary and sentiment word lists (Notre Dame SRAF).
# Source : https://sraf.nd.edu/loughranmcdonald-master-dictionary/
# File   : Loughran-McDonald_MasterDictionary_1993-2025.csv on Google Drive (id below; copy the new id
#          from the "CSV Format" link when SRAF posts a new version).
# Units  : sentiment columns hold the YEAR a word joined the list; 0 = not in it; negative = removed.
# Use    : tone = (positive - negative) / total words, words upper-cased.
# Terms  : free for academic research; commercial use needs a licence. Cite Loughran & McDonald (2011 JF).
# Needs  : base R only.

file_id <- "1iq2RUf8qGFEAk1g8wQntP3habOnR3fXF"
csv <- tempfile(fileext = ".csv")
download.file(sprintf("https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t", file_id),
              csv, mode = "wb", quiet = TRUE)
md <- read.csv(csv, check.names = FALSE, na.strings = "", fileEncoding = "UTF-8-BOM")
lists <- c("Negative", "Positive", "Uncertainty", "Litigious", "Strong_Modal", "Weak_Modal", "Constraining", "Complexity")
lists <- intersect(lists, names(md))
words <- lapply(setNames(lists, lists), function(c) toupper(md$Word[!is.na(md[[c]]) & md[[c]] > 0]))
sapply(words, length)

tone <- function(text) {
  w <- regmatches(toupper(text), gregexpr("[A-Z]+('[A-Z]+)?", toupper(text)))[[1]]
  pos <- sum(w %in% words$Positive); neg <- sum(w %in% words$Negative)
  c(words = length(w), positive = pos, negative = neg, tone = (pos - neg) / length(w))
}
tone("The company reported a loss and faces litigation, but sales growth was strong.")
