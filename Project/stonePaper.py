import random
computer = random.choice([1,0,-1])
option={"st":1,"p":-1,"sc":0}
rev = {1:"st",0:"sc",-1:"p"}
you=input("Enter your choice ' st , p , sc ': ")
yourChoice=option[you]

if(yourChoice == computer):
    print("Match draw!!")

if(yourChoice == 1 and computer == -1):
    print(f"you chose {you}. Computer chose {rev[computer]}\n you lose!!")
elif(yourChoice == 0 and computer == -1):
    print(f"you chose {you}. Computer chose {rev[computer]}\n you Win!!")
elif(yourChoice == 1 and computer == 0):
    print(f"you chose {you}. Computer chose {rev[computer]}\n you win!!")
elif(yourChoice == -1 and computer == 0):
    print(f"you chose {you}. Computer chose {rev[computer]}\n you lose!!")
elif(yourChoice == -1 and computer == 1):
    print(f"you chose {you}. Computer chose {rev[computer]}\n you Win!!")
elif(yourChoice == 0 and computer == 1):
    print(f"you chose {you}. Computer chose {rev[computer]}\n you lose!!")

