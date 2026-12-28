age = input("Enter your age: ")    # for example: "Abed"
Age = int(age)                     # 48
second = Age * 3156e4              # converting years to seconds
minute = second / 60               # converting second to minuts 
hour = minute / 60                 # converting minuts to hours

print("Second is: ", second)        # Second is: 1514880000.0 
print("Minute is: ", minute)        # Minuts is: 25248000.0
print("Hour is: ", hour)            # Hour is: 420800.0
