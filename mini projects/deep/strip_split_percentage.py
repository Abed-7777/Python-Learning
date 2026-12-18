def load_words(filename):
    words = []
    with open(filename, "r") as f: 
       for line in f: 
           for word in line.strip().split():
               words.append(word) 
    return words            

def count_frequency(words):
    counts = {}
    for word in words: 
        counts[word] = counts.get(word, 0) + 1 
    return counts

def top_words(counts, n=3):
    # We need the total number of words to calculate percentages
    # Since counts only has unique words, we'll sum all its values
    total_count = sum(counts.values())

    tuples = []
    for word, count in counts.items():
        # Calculate percentage: (word_count / total) * 100
        percentage = (count / total_count) * 100
        tuples.append((word, count, percentage))

    tuples.sort(key=lambda item: item[1], reverse=True)
    return tuples[:n]

# --- Update your print loop at the bottom like this ---
def unique_words(words):
    return set(words)                     

all_words = load_words("shopping.txt")    
freq = count_frequency(all_words)
top = top_words(freq) 
unique = unique_words(all_words)  

print(f"Total words: {len(all_words)}")
print(f"Unique words: {len(unique)}")

print("\nTop Words Analysis:") # Adding a header for clarity
for word, count, percent in top:
    print(f"{word}: {count} ({percent:.2f}%)") # .2f rounds to 2 decimal places   