characters = ["Harry", "Ron", "Hermione", "Hagrid", "Dumbledore", "Voldemort"]
from random import *
shuffle(characters)

for i in range (len(characters)):
    if i == len(characters) - 1:
        print(f"{characters[i]}.")
    elif i == len(characters) -2:
        print(f"{characters[i]} and", end=" ")
    else:
        print(f"{characters[i]},", end=" ")
        
