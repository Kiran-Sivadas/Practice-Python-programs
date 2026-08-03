n=int(input("Enter the no.of values you want to enter: "))
l=[]
for i in range(n):
    a=int(input("Enter the a value : "))
    if a>=100:
        l.append("over")
    else:
        l.append(a)
print(l)
    
