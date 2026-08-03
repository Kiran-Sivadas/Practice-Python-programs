l=[x for x in input("Enter Your Sentence : ").strip()]
l=l.lower()
print(l)
d=dict()
for x in l:
    if x in d:
        d[x]+=1
    else:
        d[x]=1
print(d)
