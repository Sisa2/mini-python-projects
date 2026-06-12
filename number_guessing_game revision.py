import random 

random_number = random.randint(1,100)
while True:
    guessed_number = int(input("Enter the guessed number (1, 100): "))

    if guessed_number == random_number:
        print("Congratulations you guessed the right number ")

    elif guessed_number < random_number :
        print("Too low !")

    elif guessed_number > random_number :
        print("Too high !")

    else:
        print("Invalid input")
        break