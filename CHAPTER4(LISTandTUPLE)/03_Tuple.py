a=(1,2,3,"naveen",True,2,4)# it si immutable.
print (type(a))

no=a.count(2)
print(no)# count the no of occurance

n= a.index(2)
print(n)# give the index of first occurance.

b=(1,2,3)
c=(5,6,7)
d=c+b
print(d)# concatinate two tuple
print(1 in b)# it will return true or flase

n =(1,2,3)
e,w,q =n
print(e)
print(w)
print(q)