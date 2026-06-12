# Loop
    # Ask: roll the dice? (y/n)
    # If user enters y 
    #     Generate two random numbers 
    #  Print them 
    # If user enters n 
    # Print thank you message
    # Terminate
    # Else
    #    Print invalid choice 



import random 

while True:
    roll = input("Roll the dice ? (y/n): ").lower()
    if roll == 'y' :
        num1 = random.randint(1,6)
        num2 = random.randint(1,6)
        num = (num1 , num2)    
        print(num)  # Here i could use f strings 

    elif roll == 'n' :
        print("Thank you for playing.")  
        
        break
    else:
        print("Invalid choice")    

