def menu():
    print("1: Add tel", end ='\t\t')
    print("2: Delete tel", end ='\t\t')
    print("3: Search tel")
    print("4: Change tell", end ='\t\t')
    print("5: Change name", end ='\t\t')
    print("6: Display all")
    print("7: Exit")
    while True: 
        try:
               choose = int(input("Select 1 to 7: "))
               break 
        except ValueError:
            print("Please enter number just between 1 to 7!")     
    return choose 
def add(telBook):
    name = input("Enter name: ")
    telno = input("Enter telno: ") 
    if name not in telBook: 
        telBook[name] = telno
    else: 
        print(name, "is already existed")
    return telBook 
def delete(telBook):
    name = input("Enter name: ")
    if name in telBook: 
        del telBook[name]
    else: 
        print(name, "not found")
    return telBook 
def search(telBook):
    name = input("Enter name: ") 
    if name in telBook:  
           print("Telno :", telBook[name]) 
    else: 
        print(name, "not found")    
def changeTel(telBook): 
    name = input("Enter name: ")
    telNo = input("Enter new telno: ") 
    if name in telBook:
        telBook[name] = telNo 
    else: 
        print(name, "not found")
    return telBook 
def changeName(telBook): 
    oldName = input("Enter oldName: ")
    newName = input("Enter newName: ")
    if oldName in telBook:
        telBook[newName] = telBook.pop(oldName) 
    else: 
        print(oldName, "not found")
    return telBook 
def printAll(telBook):
    for name in telBook:
        print(name, ":", telBook[name], end ='\t')
    print() 
telBook = {"Abed": "09034024306", "Amin" : "09309972717", "Masih" : "09967772222"}
while 1:
    choose = menu()
    if choose == 7:
        break 
    elif choose == 1:
        while True:
            try: 
                n = int(input("Enter  amount tel: "))
                break 
            except ValueError:
                print("Please enter a valid quantity!")  
        for i in range(1, n + 1): 
                     telBook = add(telBook)            
    elif choose == 2:
        telBook = delete(telBook)
    elif choose == 3: 
        search(telBook) 
    elif choose == 4: 
        telBook = changeTel(telBook)
    elif choose == 5:
        telBook = changeName(telBook) 
    elif choose == 6: 
        printAll(telBook) 
    else: 
        print("Invalid choose number")
    print("-" * 60)                                                    