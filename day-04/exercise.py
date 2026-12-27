# Exercise 1: Name
name = input("Enter your name: ").strip()
if name == "":
    print("Name is required")
else:
    print(f"Hello, {name}")

# Exercise 2: Even or odd
number_text = input("Enter a number: ").strip()
if number_text.isdigit():
    number = int(number_text)
    if number % 2 == 0:
        print(f"{number} is an even number")
    else:
        print(f"{number} is an odd number")
else:
    print("Please enter digits only")

# Exercise 3: Email
email = input("Enter your email: ").strip()
if "@" in email and "." in email:
    print("Valid email")
else:
    print("Invalid email")

# Exercise 4: Yes or no
answer = input("Do you agree? (yes/no): ").strip().lower()
if answer == "yes":
    print("You agreed")
elif answer == "no":
    print("You did not agree")
else:
    print("Please type yes or no")