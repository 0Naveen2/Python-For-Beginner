s ={2,8,4,1,1,8,"naveen"} # it can store multiple data type. 
s.add(45)
print(s)

print("length of set")
print(len(s))

print("remove and element")
s.remove(8)
print(s) # update the set and remove the elemet from it

a={1,4,5,2}
b={3,2,8,10}
print(b.union(a))
print(a.intersection(b))

print(a-b)# it will give all the value of a that don't exit in b and vise versa(b-a)

# we canot update the list in set because set me list store nhi ho sakta .
g={1,2,"naveen",[2,4]} # also because there is no indexcing in set.
print(g)