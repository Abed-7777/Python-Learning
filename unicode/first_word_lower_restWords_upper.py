s = input("Enter a string: ")
wordsIns = s.split()
result = ""
for word in wordsIns:
    result += word[0].lower() + word[1:].upper() + " "
print(result)      