import random
def play_game():
    number = random.randint(1, 200)
    guesses_taken = 0
    max_attempts = 6
    print("\nI am thinking of a number between 1 and 200.")
    print(f"You have {max_attempts} attempts to guess it.")
    while guesses_taken < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            if guess < 1 or guess > 200:
                print("Please enter a number between 1 and 200.")
                continue
            guesses_taken += 1
            if guess < number:
                print("Too low!")
            elif guess > number:
                print("Too high!")
            else:
                print(f"\nCongratulations! You guessed the number {number}!")
                print(f"You took {guesses_taken} guesses.")
                return
        except ValueError:
            print("Invalid input. Please enter a number.")
    print(f"\nSorry! You used all {max_attempts} attempts.")
    print(f"The number was {number}.")
print("------- Number Guessing Game --------")
name = input("Enter your name: ")
print(f"Welcome, {name}!")
while True:
    play_game()
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again not in ["yes", "y"]:
        print("Thank you for playing!")
        break