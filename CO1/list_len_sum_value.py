n=int(input("Enter The Limit : "))
l=[]
k=[]
m=[]
for i in range(n):
    a=int(input("Enter elements for 1st list : "))
    l.append(a)
    b=int(input("Enter elements for 2nd list : "))
    k.append(b)
l1=len(l)
l2=len(k)
if l1==l2:
    print("Both Lists have same length, Which is : ",l1)
else:
    print("List 1 has :" ,l1," Characters \n List 2 has :",l2,"characters")
sum1=0
sum2=0
for i in range (n):
    sum1=sum1+l[i]
    sum2=sum2+k[i]
if sum1==sum2:
    print("Both Lists have same total sum, Which is : ",sum1)
else:
    print("List 1 has a sum of:" ,sum1,"\nList 2 has a sum of :",sum2)
set1=set(l)
set2=set(k)
set3=set(m)
set3=set1.intersection(set2)
print(set3)

