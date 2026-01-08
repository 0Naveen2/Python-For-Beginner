# using tem variable
a = 5
b = 6
temp = a
a = b
b = temp
print(f"The value of a : {a}\nThe value of b: {b}")

# without temp variable
c=2
d=1
c,d = d,c
print (c,d)