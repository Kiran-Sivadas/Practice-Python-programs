count=0
l=[]
i=1
for i in range(1,101):
    if i%2==0:
        l.append(i)
        count=count+1
print("no.of Even Numbers : ",count)
print("They are :")
print(l)
