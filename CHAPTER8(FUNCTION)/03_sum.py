def sum(n):
    if(n==1):
        return 1
    return sum(n-1) + n

n=int(input())
c =sum(n)
print(c)
# print(sum(n))


# wihout function
for i in range(1,n+1):
   s = s+i 
print("sum: ",s)