def Broker(sell):
    return sell * rate / 100 

def Triangle(price):
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    c = int(input("Enter c: "))
    p = (a + b + c) / 2
    s = (p * (p - a) * (p - b) * (p * c)) ** 0.5 
    kol = s * price + Broker(s * price)
    print(kol)
def Square(price):
    a = int(input("Enter a: "))
    s = a * a
    kol = s * price + Broker(s * price)
    print(kol)
def Rectangle(price):
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    s = a * b
    kol = s * price + Broker(s * price)
    print(kol)
def Circle(price):
    r = int(input("Enter r: "))
    s = r * r * 3.14
    kol = s * price + Broker(s * price)
    print(kol) 
    
def Menu():
    while 1:
        print("*" * 70)
        print(" " * 16, "1: Square") 
        print(" " * 16, "2: Rectangle")  
        print(" " * 16, "3: Triangle")  
        print(" " * 16, "4: Circle") 
        print(" " * 16, "5: Exit") 
        sel = int(input(" " * 10 + "Select from 1 ... 5: ")) 
        if sel in [1, 2, 3, 4, 5]:
            return sel  

while True:
    sel = Menu() 
    if sel == 5:
        break
    price = int(input("Enter price: "))
    rate = int(input("Enter rate: "))
    
    if sel == 1:
         Square(price)
    elif sel == 2:
         Rectangle(price)  
    elif sel == 3:
         Triangle(price) 
    elif sel == 4:
         Circle(price)                        