import random

print("===================================")
print("      NUMBER GUESSING GAME")
print("===================================")
print("I have selected a number between 1 and 100.")
print("Try to guess it!")
print()

# Generate random number
secret_number = random.randint(1, 100)

attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.\n")

        elif guess > secret_number:
            print("Too high! Try a lower number.\n")

        else:
            print("\n🎉 Congratulations!")
            print(f"You guessed the number {secret_number} correctly.")
            print(f"Total attempts: {attempts}")
            break

    except ValueError:
        print("Please enter a valid number.\n")