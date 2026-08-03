n=int(input("Enter the size : "))
l=[]
k=[]
for i in range(n):
    a=int(input("Enter the Element : "))
    l.append(a)
for i in range(len(l)):
    if l[i]>0:
        k.append(l[i])
print(l)
print(k)
