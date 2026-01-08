panch=''' !@%$^*(#){,}"/.`-<>=+ '''
string =input("Enter your string: ")
enpty_string =" "
for i in string:
    if(i not in panch):
        enpty_string +=i

print(enpty_string)