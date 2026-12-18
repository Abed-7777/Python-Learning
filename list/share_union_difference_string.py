def readList():
    s = input("enter list elements: ")
    s.split()
    return s 
def share(l1, l2):
    l3 = []
    for i in l1:
        if i in l2 and i not in l3:
            l3.append(i)
    return l3
def difference(l1, l2):
    l3 = [] 
    for i in l1:
        if i not in l2 and i not in l3:
            l3.append(i)  
    return l3 
def union(l1, l2): 
    l3 = [] 
    for i in l1:
        if i not in l3:
            l3.append(i)
    for i in l2:
        if i not in l3:
            l3.append(i)
    return l3 
list1 = readList()
list2 = readList()
print("List1 is", list1) 
print("List2 is", list2) 
list3 = share(list1, list2)
print("Share is", list3) 
list3 = difference(list1, list2)
print("Difference list1 from list2 is", list3)
list3 = difference(list2, list1)
print("Difference list2 from list1 is", list3)
list3 = union(list1, list2)
print("Union is", list3)                                          