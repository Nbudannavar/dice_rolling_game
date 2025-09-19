# ask:roll the dice?
# If user enters y
#   generate 2 random numbers
#   print them
# if user enters n
#   print thank you message
#   terminate
# else
#   print invalid choice
import random

def roll_dice():
    return random.randint(1, 6), random.randint(1, 6)

while True:
    user_input = input("Roll the dice? (y/n): ").strip().lower()
    
    if user_input == 'y':
        die1, die2 = roll_dice()
        print(f"You rolled: {die1} and {die2}\n")
    elif user_input == 'n':
        print("Thank you for playing!")
        break
    else:
        print("Invalid choice!")
