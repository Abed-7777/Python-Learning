usernames = ["alice", "bob", "carol", "Joe"]
passwords = ["hunter2", "P@ssw0rd", "12345678", "bou@"] 


    
def mask_pass(pw):
    return list(map(lambda pw: pw[:2] + "*" * max(len(pw) - 4, 0) + pw[-2:], passwords))         
    
pairs = list(map(
    lambda pair: f"{pair[0]}: {pair[1]}", zip(usernames, mask_pass(passwords)) 
))    
print(pairs) 