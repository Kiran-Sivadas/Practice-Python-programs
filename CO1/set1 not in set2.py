n=int(input("Enter The Limit for 1st list : "))
l=[]
for i in range(n):
    a=input("Enter the Colour : ")
    l.append(a)
m=int(input("Enter The Limit for 2nd list : "))
k=[]
for i in range(m):
    b=input("Enter the Colour : ")
    k.append(b)
set1=set(l)
set2=set(k)
set3=set1.difference(set2)
set3=list(set3)
print("Elements in First list but not in Second list",set3)

