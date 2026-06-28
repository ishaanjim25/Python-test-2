def multiply(a,b):
    return (a*b)
def division(a,b):
    return(a/b)
def add(a,b):
    return(a+b)
def sub(a,b):
    return(a-b)

print("Please select your operation...")
print("a.Add\nb.Substract\nc.Multiply\nd.Divide")

c=input("Please enter a letter a/b/c/d:")

try:
    n1= float(input("Enter first number: "))
    n2= float(input("Enter second number: "))

    if c=='a':
      print(n1,"+",n2,"=",add(n1,n2))

    elif c=='b':
     print(n1,"-",n2,"=",sub(n1,n2))

    elif c=='c':
     print(n1,"*",n2,"=",multiply(n1,n2))

    elif c=='d':
     print(n1,"/",n2,"=",division(n1,n2))

except ZeroDivisionError:
     print(" Division by zero is not allowed")
except ValueError as e:
    print("Execpection:",e)

else:
    print("Invalid input")

    