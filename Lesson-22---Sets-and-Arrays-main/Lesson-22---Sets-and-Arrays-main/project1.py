x={"Anya",True,13,(1,2,3,4)}
print(x)
y=set([2,3,2,4,"Anya"])
print(y)
z=x.intersection(y)
print("Intersection=",z)
a=x.union(y)
print("Union=",a)
v=x.difference(y)
print("x-y=",v)

p=x.symmetric_difference(y)
print("Symmetric difference=",p)