f=open("line.txt",'w')
print("Enter The Content For File :")
str=input()
f.write(str)
f.close()

l=[]
f=open("line.txt",'r')
s=f.readlines()
for i in s:
    l  = [p.strip() for p in i.split('.') if p.strip() != '']
print()
print(l)
