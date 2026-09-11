import random

# Available choices
choices = ["s", "w", "g"]

# Computer randomly selects one choice
computer = random.choice(choices)

# User input
user = input("Enter s (Snake), w (Water), g (Gun): ").lower()

print("Computer chose:", computer)
print("You chose:", user)

# Validate input
if user not in choices:
    print("Invalid Input!")

# Draw
elif user == computer:
    print("Match Draw!")

# User Wins
elif (user == "s" and computer == "w") or \
     (user == "w" and computer == "g") or \
     (user == "g" and computer == "s"):
    print("🎉 You Win!")

# Computer Wins
else:
    print("💻 Computer Wins!")