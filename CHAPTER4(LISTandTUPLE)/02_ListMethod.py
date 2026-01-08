# agr list pe koi method use karenge to wo original list ko hu chagne kr dega lkein string me aisa nhi hota tha isliye usko print krna padtha tha.

# for exapmle string me method use krte hai to wo har baar ek naya string ban jata tha isliye usko har baar print krna padta tha 

# n = "naveen Kumar"
# m="Naveen kumar Naveen"
# print(len(n))
# print(n.endswith("een"))
# print(n.startswith("an"))
# print(n.capitalize()) # capitalize only the first alphabet.


#  lets see list now.
group = ["naveen",1,3.4,"apple"]
print(group)
group.append("Deepak") 
print(group) # Thats why list are mutable.


n=[1,5,8,2,4,6]
print(n)
print("sum of list")
print(sum(n))
print("sorting")
n.sort()
print(n)
print("reversing")
n.reverse()
print(n)
print("Appending/adding at last")
n.append(9)
print(n)

# and you can see that every time list is getting updated (original list)

print("interst at index 4")
n.insert(4,7)
print(n)

print("delete from index 7, use to delete at particular index")
value= n.pop(7) # its just return the value...no the complete lit.
print(value)# that means it is just a return  the value if we will print it directly
print(n) 

print("remove a elemet directly from the list")
n.remove(7)
print(n)


# coutn no of 0
z=[1,3,0,8,0,4,0,4,0]
x = z.count(0)
print(x)