a=int(input("Enter Your Starting Year"))
b=int(input("Enter the Final Year"))
print("The Leap years Among These Range are: ")
for a in range(a,b+1):
      if a%4==0:
        print(a)
