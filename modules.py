import random
num = random.randint(1, 50)
while True:
    guess = int(input("Guess the number: "))
    if guess > num:
        print("Too High")
    elif guess < num:
        print("Too Low")
    else:
        print("Correct! You guessed the number.")
        break

from datetime import date
dob = input("Enter your date of birth (YYYY-MM-DD): ")
year, month, day = map(int, dob.split("-"))
birth_date = date(year, month, day)
today = date.today()
age = today.year - birth_date.year
if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1
print("Date of Birth:", birth_date)

import math
num = int(input("Enter a number: "))
print("Square root:", math.sqrt(num))
print("Factorial:", math.factorial(num))
print("Ceiling value:", math.ceil(num))
print("Floor value:", math.floor(num))
print("Your Age:", age, "years")
