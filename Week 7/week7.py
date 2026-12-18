import random

letters = "abcdefghijklmnopqrstuvwxyz"
input_letters = random.choice(letters)

print(input_letters)
if input_letters in "aeiou":
    putput = "vowel"
elif input_letters == "y":
    output = "It depends"
else:
    output = " constonant"

print(output)
