import random

computer = random.choice(["sc", "st", "p"])
I = str(input("Choose one (sc, st, p): "))
print(f"Computer chose: {computer}")

if computer == I:
    print("Draw")
elif computer == "sc" and I == "st":
    print("You won.")
elif computer == "p" and I == "sc":
    print("You won.")
elif computer == "st" and I == "p":
    print("You won.")
else:
    print("Computer won.")   
