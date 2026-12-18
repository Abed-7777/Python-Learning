users = [("alice", 3), ("bob", 10), ("charlie", 7)]

scores = list(map(lambda pair: pair[1], filter(lambda p: p[1] >= 7, users)))
print(scores) 