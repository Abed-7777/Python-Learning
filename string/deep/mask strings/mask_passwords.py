def mask_password(pw, visible=2):
    if visible < 1 or (visible * 2 > len(pw)):
        return pw 
    head = pw[:visible]
    tail = pw[-visible:] 
    middle = "*" * (len(pw) - (visible * 2))  
    return head + middle + tail 

def strength(pw):
    L = len(pw)
    if L == 1:
        return "too short" 
    elif 1 < L < 8:
        return "weak"
    elif 8 <= L <= 11:    
        return "medium" 
    else: 
        return "strong"        

passwords = [
    "Tr0ub4dor&3",                     
    "sunshine",                        
    "P@ssw0rd!2024",                   
    "sunshine",                        
    "x",                              
]                                      
for password in passwords:                                       
    s = strength(password)                                            
    masked = mask_password(password)
    dup = "⚠️  duplicate!" if passwords.count(password) > 1 else "" 
    print(f"{masked} - {s} {dup}")   