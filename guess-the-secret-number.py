
import random

print("Welcome to Guess the Secret Number! Beat the computer.")
print("I'm thinking of a number between 1 and 100.")

def validation_difficulty():
    while True:
        user_choice = input("Choose the difficulty. Type 'easy' or 'hard':\n").strip().lower()
        if user_choice in ("easy", "hard"):
            return user_choice
        print("Invalid input")

def difficulty(user_input):
    if user_input == "easy":
        print("You have 10 attempts")
        return 10
    else:
        print("You have 5 attempts")
        return 5

def validation_number():
    while True:
        try:
            number_tip = int(input("Guess the number:\n"))
            if 1 <= number_tip <= 100:
                return number_tip
            print("The number must be between 1 and 100")
        except ValueError:
            print("Invalid input")

def validation_continue():
    while True:
        lets_continue = input("Play again? Type 'yes' to continue or 'no' to quit:\n").strip().lower()
        if lets_continue in ("yes", "no"):
            return lets_continue
        print("Invalid input")

def guessing_game():
    computer_choice = random.randint(1, 100)
    val_diff = validation_difficulty()
    result_attempts = difficulty(val_diff)
    val_num = validation_number()

    while result_attempts > 0:
        if val_num < computer_choice:
            result_attempts -= 1
            print(f"The number is too small. You have {result_attempts} attempts left")
        elif val_num > computer_choice:
            result_attempts -= 1
            print(f"The number is too high. You have {result_attempts} attempts left")
        else:
            return "You won! Congratulations!"
        
        if result_attempts <= 0:
            return "You've run out of attempts. The computer won!"
        val_num = validation_number()
        
guess_game = guessing_game()
print(guess_game)

while True:
    ask_to_continue = validation_continue()
    if ask_to_continue == "yes":
        guess_game = guessing_game()
    else:
        break


