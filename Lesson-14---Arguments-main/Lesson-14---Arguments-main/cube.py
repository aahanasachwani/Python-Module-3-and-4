def cube(number):
    return number*number*number
def by3 (nope):
    if nope%3==0:
        return cube(nope)
    else:
        return False
print(by3(9))
print(by3(7))