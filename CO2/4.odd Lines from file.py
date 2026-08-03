f=open("odd.txt",'w')
print("Enter Your Content For File : ")
str=input()
f.write(str)
f.close()

l=[]
with open("odd.txt",'r') as infile:
    for line in infile:
        l=line.split('.')
l=[s.strip() for s in l]
with open("oddline.txt",'w') as outfile:
    for i,x in enumerate(l,start=1):
        if i%2!=0:
            outfile.write(x+'.\n')
with open("oddline.txt",'r') as f:
    s=f.read()
    print(s)


