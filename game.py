print("NUMBER GUESSING GAME")
print("\'2023 Moroslasher.")

import random

number = (random.randint(1, 10))

n = 0

while n != number:
  print("Guess a number between 1 and 10!")
  n=int(input())
  if n == number:
    print("Correct!")
  else:
    print("Incorrect.")
