import random

def number_guessing_game():
    secret = random.randint(1, 100)  # Computer picks a number
    attempts = 0
    max_attempts = 7

    print("Welcome to the Number Guessing Game!")
    print("I have chosen a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it correctly.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess == secret:
                print(f"Congratulations! You guessed it in {attempts} attempts.")
                break
            elif guess < secret:
                print("Too low! Try again.")
            else:
                print("Too high! Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    if guess != secret:
        print(f"Game over! The number was {secret}")

if __name__ == "__main__":
    number_guessing_game()
