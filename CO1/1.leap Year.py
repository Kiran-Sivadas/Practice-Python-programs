current=int(input("Enter the Current Year : "))
final=int(input("Enter the Final Year : "))
leap_found = False
for x in range(current,final+1):
    if((x%4==0 and x%100!=0) or (x%400==0)):
        print(x)
        leap_found=True
if(leap_found==False):
    print("No Leap Years Found")
