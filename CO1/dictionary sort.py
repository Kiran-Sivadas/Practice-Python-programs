d={}
n=int(input("Enter limit of dictionary : "))
for i in range(n):
    key=input("Enter key : ")
    value=input("Enter value : ")
    d[key]=value
d2=sorted(d.items())
d2=dict(d2)
print("Sorted list :")
print(d2)
print("Descending Order :")
d3=sorted(d2.keys(),reverse=True)
print(d3)
