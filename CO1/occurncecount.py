n=input("Enter Your String : ")
words=n.lower().split()
count=dict()
for word in words:
    if word in count:
        count[word]+=1
    else:
        count[word]=1
print(count)
