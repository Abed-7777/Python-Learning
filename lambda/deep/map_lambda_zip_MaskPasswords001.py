usernames = ["alice", "bob", "carol", "Joe"]
passwords = ["hunter2", "P@ssw0rd", "12345678", "boo"] 

def mask_pass(passwords):
    return list(map(lambda pw: pw[:2] + "*" * (len(pw) - 4)  + pw[-2:] if len(pw) > 4 
                    else "*** to shore ***"
                    , passwords))

pairs = list(map(
    lambda pair: f"{pair[0]}: {pair[1]}",
    zip(usernames, mask_pass(passwords))
))

print(pairs)
# ['alice: hu*****2', 'bob: P@*****rd', 'carol: 12****78']
