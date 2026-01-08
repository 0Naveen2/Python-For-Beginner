def greatest(a,b,c):
    if(a>b and a>c):
        print(f"{a} is bigger")
    elif(b>a and b>c):
        print(f"{b} is big")
    else:
        print(f"{c} is big")
    
a=4
b=5
c=2
greatest(a,b,c)