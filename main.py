
import random

print("Welcome to my Number Guessing Game!")

play_again = "y"

while play_again == "y":

    print("Choose a difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "4":
        print("Thanks for playing!")
        break

    if choice == "1":
        max_number = 20
        attempts = 7
    elif choice == "2":
        max_number = 50
        attempts = 6
    elif choice == "3":
        max_number = 100
        attempts = 5
    else:
        print("Invalid choice. Try again.")
        continue

    secret_number = random.randint(1, max_number)
    guesses = 0

    print("I have picked a number!")
    print("Try to guess it.")
    print("You can type 'quit' to leave the game.")

    while attempts > 0:

        print("Attempts left:", attempts)
        answer = input("Your guess: ").lower().strip()

        if answer == "quit":
            print("You left the game.")
            break

        if not answer.isdigit():
            print("Please enter a number.")
            continue

        guess = int(answer)

        if guess < 1 or guess > max_number:
            print("Choose a number within the correct range.")
            continue

        guesses = guesses + 1
        attempts = attempts - 1

        if guess == secret_number:
            print("Congratulations! You guessed the number!")
            print("Number of guesses:", guesses)
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

    else:
        print("You ran out of attempts.")
        print("The correct number was:", secret_number)

    if answer == "quit":
        break

    play_again = input("Do you want to play again? (y/n): ").lower()

print("Game ended.")
