import random

print("🎮 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("📈 Too low! Try a higher number.")
        elif guess > number:
            print("📉 Too high! Try a lower number.")
        else:
            print("\n🎉 Congratulations! You guessed it!")
            print(f"The number was {number}.")
            print(f"You got it in {attempts} attempts! 🏆")
            break

    except ValueError:
        print("❌ Please enter a valid number.")