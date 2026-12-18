import random

number = random.randint(1, 100)
max_guesses = 5

print("I'm thinking of a number between 1 and 100.")
print("You have", max_guesses, "guesses.")

won = False
guesses_used = 0

while guesses_used < max_guesses:
    try:
        guess = int(input("Guess " + str(guesses_used + 1) + ": "))
    except ValueError:
        print("Please enter a whole number.")
        continue  # invalid input doesn't use up a guess

    guesses_used += 1

    if guess == number:
        won = True
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")

    print("Guesses left:", max_guesses - guesses_used)

if won:
    print("You win! You got it in", guesses_used, "guesses.")
else:
    print("You lose! The number was", number)
