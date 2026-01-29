from datetime import date,time,datetime
today = date.today()
current = datetime.now()
print("Today's date is ",today)
print("Current date and time is ",current)
print("The various date components are -year=",today.year,"Month =",today.month,"date = ",today.day)