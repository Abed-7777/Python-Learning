def check_length(pw):
    """Return 1 if length >= 8, else  0"""
    return (len(pw) >= 8)
        
def check_upper(pw):
    """Return 1 if any uppercase letter, else 0"""
    for char in pw: 
        if char.isupper(): 
            return 1
    return 0 
        
def check_lower(pw):
    """Return 1 if any lowercase letter, else 0"""
    for char in pw: 
        if char.lower(): 
            return 1 
    return 0

def check_digit(pw):
    """Return 1 if any digit, else 0"""
    for char in pw: 
        if char.isdigit(): 
            return 1 
    return 0

def check_special(pw):
    """Return 1 if any char that is NOT a letter or digit, else 0.""" 
    for char in pw: 
        if char != char.upper() and char != char.lower and char != char.isdigit(): 
            return 1 
    return 0 

def score_password(pw):
    """Sum all five checks and return the score (0 - 5)"""  
    return check_length(pw) + check_upper(pw) + check_lower(pw) + check_digit(pw) + check_special(pw) 
    
def rate(score):
    """Return 'weak' (0-2), 'medium' (3) or 'strong' (4-5)."""
    if score <= 2:
        return "weak"
    elif score == 3:
        return "medium"
    else: 
        return "strong" 
    
def main():
    while True: 
        pw = input("Enter password (or 'done'): ") 
        if pw == "done":
            break 
    s = score_password(pw)
    print(f"Score: {s}/5 -> Rate: {rate(s)}")
    
main()                     
               