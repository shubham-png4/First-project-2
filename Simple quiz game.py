score = 0

answer = input("What is 5 + 3? ")
if answer == "8":
    score += 1
    print("Correct!")
else:
    print("Wrong!")

answer = input("What is 10 - 4? ")
if answer == "6":
    score += 1
    print("Correct!")
else:
    print("Wrong!")

print(f"\nYour score: {score}/2")