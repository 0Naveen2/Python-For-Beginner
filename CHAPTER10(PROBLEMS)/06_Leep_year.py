a = int(input("Enter the year: "))
if((a%400==0) or (a%4==0 and a%100!=0)):
    print("its a leap year")
else:
    print("Its not a leap year")