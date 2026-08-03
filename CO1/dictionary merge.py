d={}
n=int(input("Enter limit of dictionary : "))
for i in range(n):
    key=input("Enter key : ")
    value=input("Enter value : ")
    d[key]=value
d2={}
m=int(input("Enter limit of 2nd Dictionary : "))
for i in range(m):
    key=input("Enter key : ")
    value=input("Enter value : ")
    d2[key]=value
d3={**d,**d2}
print("Merged List : ",d3)
