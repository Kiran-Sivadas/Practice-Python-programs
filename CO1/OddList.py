n=int(input("Enter The No.of Numbers You Want to Enter : "))
l=[]
k=[]
for i in range(n):
    a=int(input("Enter the Elements: "))
    l.append(a)
for x in range(len(l)):
    if l[x]%2!=0:
        k.append(l[x])
print(l)
print(k)
    
