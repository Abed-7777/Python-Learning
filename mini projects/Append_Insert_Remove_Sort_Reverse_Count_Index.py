def menu(): 
    print("1: Append")
    print("2: Insert")
    print("3: Remove")
    print("4: Sort")
    print("5: Reverse")
    print("Count")
    print("Index")
    choose = int(input("Enter 1 to 8: "))
    return choose 
s = input("Enter list element: ")
list1 = s.split()
while 1: 
    choose = menu()
    if choose == 8:
        break 
    elif choose == 1: 
        x = input("Enter an element for append: ")
        list1.append(x)
        print("List1 is", list1)
    elif choose == 2: 
        x = input("Enter an element for insert: ")
        index = int(input("Enter index for insert: "))
        list1_len = len(list1) 
        if index <= len(list1): 
            list1.insert(index, x) 
            print("List1 is", list1)
        else: 
            print("Enter index <", list1_len)  
    elif choose == 3:
        x = input("Enter element for remove: ")
        list1.remove(x)
        print("List1 is", list1)
    elif choose == 4:
        list1.sort()
        print("List1 is", list1)
    elif choose == 5:
        list1.reverse()
        print("List1 is", list1) 
    elif choose == 6: 
        x = input("Enter element for count: ")
        if x in list1:
            print("Count is", list1.count(x))
        else: 
            print("The Element is not in list1")
    elif choose == 7:
        x = input("Enter element for Index: ")
        list1_len = len(list1) 
        if index <= len(list1):
            index = list1.index(x)
            print("index is", index) 
        else: 
            print("Index is <", list1_len) 
    else: 
        print("Invalid choose")
print("-" * 40)                                                                     