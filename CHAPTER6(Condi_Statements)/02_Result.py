print("Enter you marks of 5 subject out of 100!")
marks1 = int(input("Enter your marks1: "))
marks2 = int(input("Enter your marks2: "))
marks3 = int(input("Enter your marks3: "))
marks4 = int(input("Enter your marks4: "))
marks5 = int(input("Enter your marks5: "))

# avg_marks = (marks1+marks2+marks3+marks4+marks5)/5
total = ((marks1+marks2+marks3+marks4+marks5)/500)*100

if(total >=70):
    print("Your are first!!")
elif(total<70 and total >=33):
    print("Your are second")
else:
    print("You are fail😔")