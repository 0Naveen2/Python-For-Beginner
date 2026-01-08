import os
directory_path = '/'  #specify directory you want to list
contents = os.listdir(directory_path) # se os module to list the directory

# 1st method
print(contents)

# 2nd method
for item in contents:# for each file and directory name
    print(item)