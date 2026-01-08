a = input("Enter the string: ")
w = a.split()
print(w)
for i in range(len(w)):
    w[i]=w[i].lower()
print(w)
w.sort()
# print(w)

# another method
for i in w:
    print(i)
    
