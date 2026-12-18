# calculation 
def load_words(filename):
    words = []
    with open(filename, "r") as f: 
        for line in f:
            for word in line.strip().split():
                clean = word.strip(".,;:!?\"'()[]{}").lower()
                if clean: 
                    words.append(clean)   
    return words 

STOP_WORDS = {
    "the", "and", "for", "are", "was", "were", "with", "that", "this",
    "from", "have", "has", "had", "its", "his", "her", "their", "they",
    "you", "your", "will", "would", "can", "could", "should", "not",
    "but", "all", "also", "after", "before", "into", "over", "under",
    "been", "being", "does", "did", "do", "an", "or", "of", "to", "in", "a", "as", "he", "if", "then"
}

def count_frequency(words):
    counts = {}
    for word in words:
        if word not in STOP_WORDS: 
            counts[word] = counts.get(word, 0) + 1 
    return counts 

groups = [
    ["iran", "iranian", "iran's", "iranians"],
    ["missile", "missiles", "missile's"],
    ["attack", "attacks", "attacked", "attacking", "strike", "strikes", "struck"],
    ["military", "militarily", "militarized"],
    ["capability", "capabilities", "capable"],
    ["defense", "defenses", "defensive", "defend", "defending"],
    ["threat", "threats", "threatening", "threatened"],
    ["nuclear", "atomic", "nukes", "nuke"],
]

def merge_groups(counts, groups):
    merged = dict(counts)
    for group in groups:
        total = 0
        for word in group:
            total += merged.pop(word, 0)
        merged[group[0]] = total
    return merged

def top_words(counts, n = 4):
    tuples = []
    totals = sum(counts.values())
    
    for word, count in counts.items():
        percentage = (count / totals) * 100
        tuples.append((word, count, percentage))
    tuples.sort(key = lambda item: item[1], reverse = True)
    return tuples[: n]
    
def unique_words(words):
    return set(words)     
        
all_words = load_words("news.txt") 
freq = count_frequency(all_words)
freq = merge_groups(freq, groups)   # <-- new
top = top_words(freq) 
unique = unique_words(all_words)

print(f"Total Words: {len(all_words)}") 
print(f"Unique Words: {len(unique)}")
print("total words in dict:", sum(freq.values()))


print("\nTop Word Analysis:")
for word, count, percentage in top:  
    print(f"{word}: {count} ({percentage:.2f}%)")
      