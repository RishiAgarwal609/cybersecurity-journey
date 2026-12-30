# Introduce the user to the program.
print("===============================================Let's make your Personal Intro Card!=================================================")
print("Please enter the following details to create your personal intro card:")

# Get Input from the User.
name = input("Enter your name: ").strip().title()
age = int(input("Enter your age: ").strip())
subject = input("Enter your favorite subject: ").strip().title()
game = input("Enter your favorite game: ").strip().title()

# Display the Personal Intro Card.
title = "Personal Intro Card"
width = 30
print("=" * width)
print(title.center(width))
print("=" * width)
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Favorite Subject: {subject}")
print(f"Favorite Game: {game}")
print("=" * width)