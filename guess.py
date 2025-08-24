import random

# Function to generate a random number
def generate_number():
    return random.randint(1, 100)

# Function to check the guess
def check_guess(secret_number, guess):
    if guess < secret_number:
        return "Too low!"
    elif guess > secret_number:
        return "Too high!"
    else:
        return "correct"

# Function to select difficulty level
def choose_difficulty():
    print("\nChoose difficulty level:")
    print("1. Easy (10 attempts)")
    print("2. Medium (7 attempts)")
    print("3. Hard (5 attempts)")

    while True:
        choice = input("Enter 1, 2 or 3: ").strip()
        if choice == "1":
            return 10
        elif choice == "2":
            return 7
        elif choice == "3":
            return 5
        else:
            print("⚠ Invalid choice. Try again!")

# Main game function
def number_guess_game():
    print("🎲 Welcome to Number Guessing Game! 🎲")
    playing = True  

    while playing:   # loop for play again
        secret_number = generate_number()
        attempts_left = choose_difficulty()
        attempts_used = 0

        print(f"\nI have choose a number between 1 and 100. You have {attempts_left} attempts!")

        while attempts_left > 0:
            try:
                guess = int(input("Enter your guess: "))
                attempts_used += 1
                attempts_left -= 1

                result = check_guess(secret_number, guess)

                if result == "correct":
                    print(f"🎉 Congratulations! You guessed it in {attempts_used} attempts.")
                    break
                else:
                    print(f"{result} | Attempts left: {attempts_left}")
            except ValueError:
                print("⚠ Please enter a valid number!")

        else:  # This executes if loop finishes without break
            print(f"❌ Game Over! The correct number was {secret_number}.")

        # Play again option
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            playing = False
            print("👋 Thanks for playing! Goodbye.")

# Run the game
number_guess_game()
