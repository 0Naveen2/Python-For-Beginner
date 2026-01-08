def pattern(n):
    if(n==0):
        return
    print(f"*"* n )
    pattern(n-1)

n =int(input())
pattern(n)
