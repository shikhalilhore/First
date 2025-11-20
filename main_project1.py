import random 
computer = random.choice([-1,0,1])
your_choice = input("Enter your choice:")
youDict = { "w":-1,"s":0 , "g":1}
reservDict = {-1:"water",0:"snack",1:"gun"}

you = youDict[your_choice]
print(f"your chose {reservDict[you]}\n computer chose {reservDict[computer]}")

if(computer==you):
    print("It's draw!")

else:
    if(computer==-1 and you ==1):
        print("You win!")
    elif(computer==-1 and you ==0):
        print("You lose!")
    elif(computer==1 and you ==-1):
        print("You lose!")
    elif(computer==1 and you ==0):
        print("You Win!")
    elif(computer==0 and you ==-1):
        print("You win!")
    elif(computer==0 and you ==1):
        print("You lose!")
    else:
        print("Something  went wrong!")
