n=int(input("Enter the limit : "))
l=[]
for i in range(n):
    a=input("Enter the name :")
    l.append(a)
k={x.split()[0] for x in l}
print('First Names are : ')
print(k)
k=list(k)
cnt=0
for i in range(len(k)):
    t='a'
    a=k[i]
    for c in a:
        if c==t:
            cnt+=1
print("The No.of 'a' in the list :",cnt)


