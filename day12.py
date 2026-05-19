'''
# scope
enemie = 1
def increase_enemies():
    global enemie
    enemie += 2
    print(f"enemies inside function: {enemie}")
increase_enemies()
print(f"enemies outside function: {enemie}")

# local  scope
def drink_potion():
    potion_strength = 2
    print(potion_strength)
drink_potion()

# global scope
player_health = 10
def drink_potion():
    potion_strength = 2
    print(potion_strength)
    print(player_health)
drink_potion()

#block scope
game_level = 3
def create_enemy():
  enemies = ["alien","zombies","skeleton"]
  if game_level<5:
    new_enemy = enemies[0]
  print(new_enemy)
create_enemy()

# global contants

'''
# build a final project of day : The number guessing game

from random import randint

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

turns = 0
# function  to check user guess against actual answer.

def check_answer(guess, answer, turns):
   if answer < guess :
      print("Too high")
      return turns-1
   elif answer > guess:
      print("Too low")
      return turns - 1
   else:
      print(f"You got it! The answer is {answer}")
# function for difficulty.
def set_difficulty():
  level = input("Choose a difficulty level,Type 'easy' or 'hard':")
  if level == "hard":
   return HARD_LEVEL_TURNS
  else :
   return EASY_LEVEL_TURNS

# choosing the random number btw 1 to 100.
def game():
  print("Welcome to the Number Guessing Game!")
  print("I'm thinking of a number between 1 to 100.")
  answer =randint(1,100)
  # print(f"pssst, the correct answer is {answer}.")

  turns = set_difficulty()

# let user guess a number .
  guess = 0
  while guess!= answer:
    print(f"You have {turns} attempts remaining to guess the number.")
    guess = int(input("Make a guess:"))
    turns = check_answer(guess, answer,turns)
  if turns ==0:
    print("You've run out of guesses, you lose the game ")
    return


game()
