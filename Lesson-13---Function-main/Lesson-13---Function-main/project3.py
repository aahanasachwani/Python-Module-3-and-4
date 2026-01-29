def add(A,B):
    return A+B
def subtract(A,O):
    return A-O
def multiply(E,I):
    return E*I
def divide(F,R):
    return F/R

print("Choose one option")
print("a.Addition")
print("b.Subtraction")
print("c.Multiplication")
print("d.Divide")

choice=(input("Enter your choice"))

num_1=int(input("Please enter the first number"))
num_2=int(input("Please enter the second digit"))

if choice=="a":
    print(num_1,"+",num_2,"=",add(num_1,num_2))
elif choice=="b":
    print(num_1,"-",num_2,"=",subtract(num_1,num_2))
elif choice=="c":
    print(num_1,"*",num_2,"=",multiply(num_1,num_2))
elif  choice=="d":
    print(num_1,"/",num_2,"=",divide(num_1,num_2))
else:
    print("In valid option !!!!!")