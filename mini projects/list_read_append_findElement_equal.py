def menu():
    print("1: Read List1")
    print("2: Read List2")
    print("3: Append List2")
    print("4: Find an element")
    print("5: Equal List1 and List2")
    print("6: Exit")
    choose = int(input("Select 1 to 6: "))
    return choose 
def readList():
    s = input("Enter an element: ").split()
    return s    
while 1: 
    choose = menu()
    if choose == 6:
        break 
    elif choose == 1: 
        list1 = readList()
        print("List1 is", list1)
    elif choose == 2: 
        list2 = readList()
        print("List2 is", list2)
    elif choose == 3: 
        list1 = readList()
        list2 = readList()
        list1 = list1 + list2 
        print("List1 is", list1)
    elif choose == 4: 
        list1 = readList()
        list2 = readList()
        search = input("Enter an element: ")
        if search in list1:
            print("Element is in list1")
        else: 
            print("Element is in list2") 
    elif choose == 5: 
        list1 = readList()
        list2 = readList() 
        if list1 == list2:
            print("List1 == List2")
        else: 
            print("List1 != List2")
    else: 
        print("Invalid choose")     
    print("-" * 40)                                                          