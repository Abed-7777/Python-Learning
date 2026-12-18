def mask_email(email, visible=5): 
    local, domain = email.split("@")
    if visible < 1 or len(local) <= visible * 2:
        return email 

    head = local[:visible]
    tail = local[-visible:]
    masked = "*" * (len(local) - (visible * 2))  
    return head + masked + tail + "@" + domain 
    
    
print(mask_email("john.doe@gmail.com"))       
print(mask_email("a@b.com"))                   
print(mask_email("john.doe@gmail.com", visible=3))     
