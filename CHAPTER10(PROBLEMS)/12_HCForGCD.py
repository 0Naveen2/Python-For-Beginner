# def gcd(x,y):
#     if(x>y):
#         s=y
#     else:
#         s=x
#     # This will give O(n) tc.
#     for i in range(1,s+1):
#         if((x%i==0) and (y%i == 0)):
#             HCF=i
#     return HCF

# x = int(input("Enter the 1st no: "))
# y = int(input("Enter the 2st no: "))
# print("GCD: ",gcd(x,y))


# we can also use while loop
x = int(input("Enter the 1st no: "))
y = int(input("Enter the 2st no: "))
while (y!=0):
    HCF = x % y
    x=y
    y=HCF
print("GCD: ",x)