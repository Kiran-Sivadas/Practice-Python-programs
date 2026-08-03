n=input("Enter the colours separate by Commas : ")
l={n.strip() for n in n.split(",")}
l=list(l)
print(l)
a=l[0]
b=l[-1]
print("First Element is : ",a)
print("Last Element is ; ",b)
