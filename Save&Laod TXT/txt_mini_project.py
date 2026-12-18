# writing shopping.txt file
with open("shopping.txt", "w") as f: 
    f.write("apples\n") 
    f.write("milk\n")
    f.write("bread\n")
    f.write("milk\n")
    f.write("eggs\n")
# reading shopping.txt file    
with open("shopping.txt", "r") as f: 
    for line in f: 
        print(line.strip()) 
# counting shopping.txt file and put them in a dictionary        
with open("shopping.txt", "r") as f:
    shopping_list = [] 
    for line in f: 
        shopping_list.append(line.strip("\n")) 
counts = {} 
for line in shopping_list:  
    counts[line] = counts.get(line, 0) + 1
            
print(counts)                          
              