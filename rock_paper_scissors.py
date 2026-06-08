import random

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

print("=" * 50)
print("      ROCK PAPER SCISSORS GAME")
print("=" * 50)

while True:

    user_choice = input(
    "\nChoose [R]ock, [P]aper, [S]cissors: "
    ).upper()

    if user_choice == "R":
        user_choice = "rock"
    elif user_choice == "P":
        user_choice = "paper"
    elif user_choice == "S":
        user_choice = "scissors"
    else:
        print("Invalid Choice")
        continue

    computer_choice = random.choice(choices)

    print("Computer Chose:", computer_choice)


    if user_choice == computer_choice:
        print("It's a Tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("\nScore Board")
    print("You      :", user_score)
    print("Computer :", computer_score)

    play_again = input("\nPlay Again? (yes/no): ").lower()

    if play_again != "yes":
        break

print("\nFinal Score")
print("You      :", user_score)
print("Computer :", computer_score)

if user_score > computer_score:
    print("Overall Winner: You")
elif computer_score > user_score:
    print("Overall Winner: Computer")
else:
    print("Match Draw")

print("Thank You For Playing!")