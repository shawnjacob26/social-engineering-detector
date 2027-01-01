import csv
import re

MIN_SCAMS = 20       # a word must appear in at least this many scams
TIMES_MORE = 10      # and be at least this many times more common in scams
REMOVED = {"p", "cs", "ppm", "uk"}   # word segments, or tied to old UK texts due to source of messages

def get_words(text):
    """Return the lowercase words in text, in order."""
    return re.findall("[a-z]+", text.lower())

# Read the messages
with open("data/private/Dataset_5971.csv", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

# Skip spam and repeated messages
messages = []
seen = set()
for row in rows:
    label = row["LABEL"].lower()
    words = get_words(row["TEXT"])
    key = " ".join(words)
    if label != "spam" and key not in seen:
        seen.add(key)
        messages.append((label, words))

# Hide every 5th message to be used for testing later
building = [m for i, m in enumerate(messages) if i % 5 != 0]

# Count how many scam and normal messages contain each word
scam_counts = {}
normal_counts = {}
total_scams = 0
total_normal = 0

for label, words in building:
    if label == "smishing":
        total_scams += 1
        counts = scam_counts
    else:
        total_normal += 1
        counts = normal_counts
    for word in set(words):
        counts[word] = counts.get(word, 0) + 1

# Keep only the words that pass both checks
print("Scams:", total_scams, "| Normal:", total_normal)

for word in sorted(scam_counts, key=scam_counts.get, reverse=True):
    scam_share = scam_counts[word] / total_scams
    normal_share = normal_counts.get(word, 0) / total_normal
    if word in REMOVED:
        continue
    if scam_counts[word] >= MIN_SCAMS and scam_share >= TIMES_MORE * normal_share:
        print(f"{word}: {scam_share:.1%} of scams, {normal_share:.1%} of normal")