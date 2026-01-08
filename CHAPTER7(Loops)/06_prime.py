n=int(input("Enter the no: "))
for i in range(2,int(n**0.5)+1): # plus one so that ii can run till that sqrt no. othere wise it will left that no.
    if(n%i == 0):
        print("it is not a prime no")
        break
else:
    print("Prime no")