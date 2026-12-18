users = [("alice", 3), ("bob", 10), ("charlie", 7)]

passed = list(filter(lambda pair: pair[1] >= 7, users))
print(passed) 