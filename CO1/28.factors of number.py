n=int(input("enter a number :"))
l=[]
for i in range(1,int((n/2)+1)):
    if n%i==0:
        l.append(i)
print("factors of number",n,"are",l)
        
