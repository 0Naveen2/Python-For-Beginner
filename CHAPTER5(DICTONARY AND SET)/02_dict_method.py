c={} #it is a empty dictonary

d = {
    "Naveen":20,
    "deeepak":20,
    "aman":28
}

print(d.items())# it return the value in tuple form
print(d.keys())
print(d.values())
d.update({"Naveen":19}) # it will update the original dict , i.e it is mutable
print(d)


print(d.get("Naveen")) # in this if the key is not there it wil give "None"
print(d["Naveen"]) # if the key dont exit it will give error 