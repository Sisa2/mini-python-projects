# Rock, paper or scissors? (r,p,s):
# Error message for invalid choice
# You choose and the computer Chooses too 
# Decide the winner and loser
# Ask to continue? (y/n)

# make a list of valid choses and check if the user's chioce is in the list to a tuple 
# use a dictinary to amp emojies  
import random


while True: 
    #try:
        computer_choice = random.choice(["r","p", "s"])
        
        your_choice = input(" Choose between rock, paper, scissor (r/p/s): ").lower()
        print(f"You chose {your_choice}")
        print(f"Computer chose {computer_choice}")
        if computer_choice == "r" and your_choice == "p" :
            print("You lose")

        elif computer_choice == "p"  and your_choice == "r":
            print("You lose")      

        elif computer_choice == "s"  and your_choice == "p" :
            print("You lose")    
        
        elif computer_choice == "s" and your_choice == "r" : 
            print("You win")    

        elif computer_choice == "p" and your_choice == "s" : 
            print("You win")  

        elif computer_choice == "r" and your_choice == "p":
             print("You win")

        elif computer_choice == "p" and your_choice == "p": 
             print("You drawed")

        elif computer_choice == "s" and your_choice == "s": 
             print("You drawed")

        elif computer_choice == "r" and your_choice == "r": 
             print("You drawed")               

        else: 
            print("Please choose a valid choice. ")

        
    

