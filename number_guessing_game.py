import random
random_number = random.randint(1,100)
user_guess = 0
attempts = 0
while user_guess!=random_number and attempts<7 :
  user_guess= int(input("enter the numebr:"))
  attempts += 1 
  if user_guess == random_number  :
    print("Congratulations! You guessed it!")
    print(f"Number of times you gussed: {attempts}")
  elif user_guess > random_number :
    print("Too high")
  elif user_guess < random_number :
    print("Too low")
if user_guess != random_number:
  print("Game Over!")
  print(f"The correct number was {random_number}")

