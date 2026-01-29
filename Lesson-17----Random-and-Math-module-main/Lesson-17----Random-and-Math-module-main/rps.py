import random 
while True:
    user=input("Enter your choice (Rock , Paper , Scissor)")
    computer= random.choice(["Rock","Paper","Scissor"])
    print("You chose",user)
    print("Computer chose",computer)
    if user==computer:
        print("Its a TIE !")
    elif user=="Rock"and computer=="Paper":
        print("You lost")
    elif user=="Rock"and computer=="Scissor":
        print("You win")
    elif user=="Paper" and computer=="Scissor":
        print("You lose")
    elif user=="Paper"and computer=="Rock":
        print("You win")
    elif user=="Scissor" and computer=="Rock":
        print("You lost")
    elif user=="Scissor" and computer=="Paper":
        print("You won")
    else:
        print("Invalid INPUT !")
    restart=input("Do you want to play again ?")
    if restart=="no":
        break

