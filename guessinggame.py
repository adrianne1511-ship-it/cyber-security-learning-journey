
import mymodules

# Start the timer
start_time = mymodules.create_time()

print("Welcome to the guessing game!")
print("Guess a number between 0 and 10.")

while True:

    guess = int(input("\nEnter your guess: "))

    # Generate a random number
    random_number = mymodules.generate_random(10)

    if guess == random_number:
        print("Congratulations! You guessed correctly!")
    else:
        print(f"Sorry! The correct number was {random_number}. Better luck next time!")

    # Ask if the user wants to play again
    play_again = input("\nWould you like to play again? (yes/no): ").lower()

    if play_again != "yes":
        break

# Stop the timer
end_time = mymodules.create_time()

# Calculate total playing time
total_time = mymodules.calculate_difference(end_time, start_time)

print("\nThanks for playing!")
print(f"You played for {total_time.total_seconds():.2f} seconds.")
