def mask_email(email):
    local, domain = email.split("@")
    if len(local) <= 4:
        return email
    
    head = local[:2]
    tail = local[-2:] 
    middle = "*" * (len(local) - 4) 
    return head + middle + tail + "@" + domain 

def mask_phone(phone):
    return "*" * (len(phone) - 5) + phone[-5:] 
    
print(mask_email("john.doe@example.com"))    
print(mask_email("bob@example.com")) 
print(mask_phone("+1-800-555-1234"))    