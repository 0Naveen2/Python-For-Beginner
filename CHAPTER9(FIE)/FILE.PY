# by default pyhone me age kuch nhi likhe ga to wo read hi leta hai jiase f = open("file.txt","r") this r is a mode which tell us we want to read the file.

st = " I am in final year 2026."
f = open("C:/ALL IN ONE/python_basic/CHAPTER9(FIE)/file.txt","w") # if the file dont exit it will create a new file with that name.
f.write(st)
f.close()

new = "I am in final year 2026."
f = open("C:/ALL IN ONE/python_basic/CHAPTER9(FIE)/file.txt","a")
f.write(new)
f.close()

f = open("C:/ALL IN ONE/python_basic/CHAPTER9(FIE)/file.txt") 
data = f.read()
print(data)
f.close()



