print(list(filter(None, [0, 1, "", "hi", [], [1]]))) 
# [1, "hi", [1]]   → drops every falsy value
