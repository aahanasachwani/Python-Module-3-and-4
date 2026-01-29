def hotelcost(nights):
    return nights*5000
def planecost(city):
    if city=="Jaipur":
        return 20000
    elif city=="Mumbai":
        return 5000
    elif city=="Bangalore":
        return 10000
def carrentcost(days):
    return 500*days
def totalcost(nights,city,extra):
    return hotelcost(nights)+planecost(city)+carrentcost(nights)+extra

print("Thee plane cost of Jaipur is", planecost("Jaipur"))
print("The car rent cost of 7 days is",carrentcost(7))
print("The total cost of travelling to mumbai for 3 days is",totalcost(3,"Mumbai",3000))
