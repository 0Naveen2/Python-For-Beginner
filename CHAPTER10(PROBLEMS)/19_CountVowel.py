#  This method will count the vowel in string but not tell you which vowel is repeting how much.
# a=input("Enter a String: ")
# a=a.lower()
# count =0
# for i in a:
#     if(i=="a" or i=="e" or i=="i" or i=="o" or i=="u"):
#         count +=1
# print(count)


# this is another method using dict to count each vowel
a=input("Tnere the sentence: ")
a=a.lower()
print(a)
vowel="aeiou"
count ={}.fromkeys(vowel,0)
print(count)

for i in a:
    if (i in count):
        count[i]+=1
print(count)