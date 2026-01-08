# # using recursion
# def febo(a):
#     if(a==1 or a==0):
#         return a
#     return febo(a-1)+febo(a-2)

# a = int(input("enter a no: "))
# for i in range(a):
#     print(febo(i))


# withour recursion
c=0
d=1
num=int((input("Enter a no: ")))
if(num<=1):
    print(c)
else:
    print(c)
    print(d)
    for i in range(1,num+1):
        feb =c+d
        c=d
        d=feb
        print(feb)