def length_of_last_word(s): 
    words = s.split()
    if len(words) == 0: 
        return 0
    return len(words[-1])
s = input("Enter a string: ")
print("Length of last word is ", length_of_last_word(s))    