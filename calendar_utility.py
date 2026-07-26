import calendar
from datetime import datetime
from datetime import date


#current = calendar.month(2026, 6)
#print(current)

print("---------")

#calendar.setfirstweekday(calendar.SUNDAY)
#calendar.prmonth(2026, 6)

print("---------")

print("Let's check and see if the year and month we selected align with todays date.")
year = int(input("What year do you want to take a look at? "))
mon = int(input("Choose which month as a number between and including 1 and 12. "))

calendar.setfirstweekday(calendar.SUNDAY)
calendar.prmonth(year, mon)

print("---------")

current1 = date.today()
print(f"The current year is {current1.year}")
print(f"The current month is {current1.month}")
print(f"The current date is {current1}")

print("---------")

if year == current1.year and mon == current1.month:
    print(f"The chosen month and year align. The current date is {current1}")
else:
    print("The given months do not align.")






