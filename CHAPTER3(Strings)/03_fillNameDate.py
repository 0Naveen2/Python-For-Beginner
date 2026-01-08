# 1st method

# name = input("Enter your name: ")
# date = "25-12-2025"
# print(f"Good Morning {name}\n\tYou are selected \n {date}")

#2nd methd
letter = "Good Morning <name>\n\tYou are selected \n <date>"
print(letter.replace("<name>","Naveen").replace("<date>","25-12-2025"))