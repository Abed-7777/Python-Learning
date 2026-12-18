users = [
    ("alice", 3),   # (name, score)
    ("bob", 10),
    ("charlie", 7),
]

# sort by score (the 2nd element)
by_score = sorted(users, key=lambda pair: pair[1])
# [('alice', 3), ('charlie', 7), ('bob', 10)]
print(by_score)
# sort by name (the 1st element)
by_name = sorted(users, key=lambda pair: pair[0])
# [('alice', 3), ('bob', 10), ('charlie', 7)]
print(by_name) 