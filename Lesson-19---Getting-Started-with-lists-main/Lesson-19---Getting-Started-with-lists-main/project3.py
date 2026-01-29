L=[9,0,7,3]
sum=0
for item in L:
    sum=sum+item
print("The sum of all the items is ",sum)

A=sum/len(L)
print("The average value of list is ",A)

L.sort()
print("The minimum value is ",L[0])
print("The maximum value is ",L[-1])