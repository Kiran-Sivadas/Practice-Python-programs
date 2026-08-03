n=int(input("Enter a Number to Compute : "))
sum=0
for i in range(1,n+1):
    a=(n**i)
    print(a,end="+")
    sum=sum+a
print()
print("Sum :",sum)
    
