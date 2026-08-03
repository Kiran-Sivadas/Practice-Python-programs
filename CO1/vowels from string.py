n=input("Enter the string : ")
l={a for a in n if a in "AEIOUaeiou"}
l=list(l)
l.sort()
print(l)
