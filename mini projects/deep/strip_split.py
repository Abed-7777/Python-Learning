def load_words(filename):
    """Read file, clean words, return a list."""
    words = []
    with open(filename, "r") as f:
        for line in f:
            for word in line.strip().split():
                words.append(word.lower())   # TODO: lowercase to count "App" and "app" as one 
    return words

def count_frequencies(words):
    """Count each word -> return a dict {word: count}."""
    counts = {}          # your dict skill
    for word in words:
        counts[word] = counts.get(word, 0) + 1   # .get() with default
    return counts

def top_words(counts, n=3):
    """Return top n as (word, count) tuples, sorted desc."""
    tuples = []                       # build list of (word, count)
    for word, count in counts.items():
        tuples.append((word, count))
    tuples.sort(key=lambda item: item[1], reverse=True)   # sort by count 
    return tuples[:n]

def unique_words(words):
    """Return a set of unique words."""
    return set(words)                 # your set skill

# --- main ---
all_words = load_words("shopping.txt")
freq = count_frequencies(all_words)
unique = unique_words(all_words)
top = top_words(freq)

print(f"Total words: {len(all_words)}")
print(f"Unique words: {len(unique)}")
for word, count in top:
    print(f"{word}: {count}") 
