l = [1,2,"naveen","deepak","apple",5]
i=0
while(i<len(l)):
    print(l[i])
    i+=1

m=["naveen","navani","deepak","aman"]
for i in m:
    if(i.startswith("n")): #startswith dont iterate with integer.
        print(i)
