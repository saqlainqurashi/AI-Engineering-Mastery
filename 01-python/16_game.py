import random

random_number = random.randint(1, 100)
user_guess = int(input("Guess a number between 1 and 100: "))
count=0

while user_guess != random_number:
    if user_guess < random_number:
        print("low! Try again with higher number.")
        count+=1
    else:
        print("high! Try again with lower number.")
        count+=1
    
    user_guess = int(input("Guess a number between 1 and 100: "))

print("Congratulations! You guessed the number.")
print(f"You took {count} attempts to guess the number {random_number}.")