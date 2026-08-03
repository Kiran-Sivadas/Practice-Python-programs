a=int(input("Enter 1st Number : "))
b=int(input("Enter the 2nd Number : "))
c=int(input("Enter the 3rd Number : "))
if (a>b and a>c):
    print("Largest Elements is : ",a)
elif (b>a and b>c):
    print("Largest Element is : ",b)
elif (c>a and c>b):
    print("Largest Element is : ",c)
else:
    print("All Elements are Equal")
