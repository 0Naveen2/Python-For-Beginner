a = int(input("Enter a no: "))

if(a==1):
    print("Not a prime no")
else:
    for i in range(2,int(a**0.5)+1):
        if(a%i == 0):
            print("its not a prime no: ")
            break
    else:
        print("Its a prime no.")