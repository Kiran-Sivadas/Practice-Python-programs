count=0
l=[]
i=1
while(i<=100):
    if i%2==0:
        count=count+1
        l.append(i)
    i=i+1     
print("The No.Of Even Numbers Are : ",count)
print("They are : ")
print(l)
