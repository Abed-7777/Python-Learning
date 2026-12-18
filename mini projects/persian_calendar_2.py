day = int(input("Enter number of a day: "))
if day < 1 or day > 365:
    print("Day should be between 1 and 365")
else: 
    month = day // 31
    if month > 6:
        month = 6
    day -= month * 31
    if day != 0:
        count = day // 30
        month += count + 1
        day -= count * 30
    else: 
        day = 31
    if day == 0:
        day = 30
        month = month -1
    print("day", day, "of", month,"th month", end =" ")     
    if month == 1:
        print("(Farvardin)", end =" ")
    elif month == 2:
        print("(Ordibehesht)", end =" ")
    elif month == 3:
        print("(Khordad)", end =" ")
    elif month == 4:
        print("(tir)", end =" ")
    elif month == 5:
        print("(Mordad)", end =" ")
    elif month == 6:
        print("(Shahrivar)", end =" ")
    elif month == 7:
        print("(Mehr)", end =" ")
    elif month == 8:
        print("(Aban)", end =" ")
    elif month == 9:
        print("(Azar)", end =" ")
    elif month == 10:
        print("(Day)", end =" ")
    elif month == 11:
        print("(Bahman)", end =" ")
    elif month == 12:
        print("(Esfand)", end =" ")
    print("of season", end =" ")
    if month > 9:
        print("Winter")
    elif month > 6:
        print("Autumn")
    elif month > 3:
        print("summer")
    else: 
        print("Spring")
                                                                           