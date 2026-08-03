import math
sq_area=lambda s:s*s
rec_area=lambda a,b:a*b
tri_area=lambda a,b,c: math.sqrt(((a+b+c)/2)*(((a+b+c)/2)-a)*(((a+b+c)/2)-b)*(((a+b+c)/2)-c))
n=int(input("Enter side of Square : "))
l=int(input("Enter the length of Rectangle : "))
b=int(input("Enter the breadth of Rectangle : "))
s1=int(input("Enter the side 1 of triangle : "))
s2=int(input("Enter the side 2 of triangle : "))
s3=int(input("Enter the side 3 of triangle : "))
print("Area of Square is : ",sq_area(n))
print("Area of Rectangle is : ",rec_area(l,b))
print("Area of triangle is : ",tri_area(s1,s2,s3))
