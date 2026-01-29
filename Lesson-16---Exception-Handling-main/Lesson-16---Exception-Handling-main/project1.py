try:
    n=int(input("Enter a Number"))
    print("The number is",n)
except ValueError as hello:
    print("the exception is",hello)