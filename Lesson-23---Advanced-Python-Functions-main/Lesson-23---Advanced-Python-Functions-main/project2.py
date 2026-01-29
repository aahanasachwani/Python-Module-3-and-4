myDict={str(x): x**2 for x in[1,2,3,4,5,]}
print(myDict)

numbers1=[1,2,3]
numbers2=[4,5,6]
result=map(lambda x,y:x+y , numbers1,numbers2)
print("Addition of two list")
print(list(result))




numms=[1,2,3,4,5]
def sq(n):
    return n*n
square=list(map(sq,numms))
print("Square of numbers in list")
print(square)

