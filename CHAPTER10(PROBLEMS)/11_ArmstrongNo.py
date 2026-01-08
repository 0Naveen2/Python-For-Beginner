
a=int(input("Enter 3 digit no: "))
n=len(str(a))
sum=0
temp=a
while(temp>0):
    digit = temp%10
    sum += digit**n
    temp = temp // 10 # floor this will remove the no after decimal

if(sum==a or a<=9):    
    print("Armstring no.")
else:
    print("Not a armstorng no")