day = input("Enter day number: ")
day = int(day)
yLen = 365
mDay = 0
month = 0

if 0 < day <= 186:
    month = day // 31 + (day % 31 > 0)
    mDay = day % 31
    
elif 186 < day <= 365:
    day -= 186
    month = day // 30 + (day % 30 > 0) + 6
    mDay = day % 30
    
else: 
    print("Bad number Entered") 
    
print("Month is", month, "Day is", mDay)    