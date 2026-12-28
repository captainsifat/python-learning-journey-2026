
print("=" * 45)
print("       Secure Registration System")
print("=" * 45)

# Username validation
while True:
    username = input("Enter your username: ").strip()

    if username == "":
        print("Error: Username is required")

    elif not username.isalpha():
        print("Error: Username must contain letters only")

    else:
        break


# Age validation
while True:
    age = input("Enter your age: ").strip()

    if age == "":
        print("Error: Age is required")

    elif not age.isdigit():
        print("Error: Age must be a number")

    elif int(age) < 1 or int(age) > 120:
        print("Error: Please enter a valid age (1-120)")

    else:
        break


# Successful registration
print("\n" + "=" * 45)
print("       Registration Successful!")
print("=" * 45)

print(f"Username : {username}")
print(f"Age      : {age}")
print("=" * 45)
