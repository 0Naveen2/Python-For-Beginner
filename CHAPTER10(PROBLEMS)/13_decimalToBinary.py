def decToBinary(n):
    if(n>1):
        decToBinary(n//2)
    print(n%2,end="")

a = int(input("Enter a no: "))
decToBinary(a)