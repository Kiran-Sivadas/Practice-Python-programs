n=input("Enter The Word : ")
a=n[0]
b=n[-1]
mid=n[1:-1]
temp=a
a=b
b=temp
c=a+mid+b
print(c)
