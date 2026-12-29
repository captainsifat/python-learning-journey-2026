print("=" * 45)
print("       SECURE REGISTRATION SYSTEM")
print("=" * 45)

# Username validation
while True:
    username = input("Enter your username: ").strip()

    if username == "":
        print("Error: Username is required")

    elif len(username) < 4:
        print("Error: Username must be at least 4 characters long")

    else:
        break


# Age validation
while True:
    age = input("Enter your age: ").strip()

    if age == "":
        print("Error: Age is required")

    elif not age.isdigit():
        print("Error: Age must be a number")

    elif int(age) < 18 or int(age) > 100:
        print("Error: Age must be between 18 and 100")

    else:
        break

#Email validation
while True:
    email = input("Enter your email: ").strip()
    if email == "":
        print("Error: Email is required")
    elif "@" not in email or "." not in email:
        print("Error: Please enter a valid email address")
    else:
        break
#Password validation
while True:
    password = input("Enter your password: ")
    if password == "":
        print("Error: Password is required")
    elif " " in password:
        print("Error: Password cannot contain spaces")
    elif len(password) < 8:
        print("Error: Password must be at least 8 characters long")
    elif not any(char.isdigit() for char in password):
        print("Error: Password must contain at least one number")
    elif not any(char.isupper() for char in password):
        print("Error: Password must contain at least one uppercase letter")
    elif not any(char.islower() for char in password):
        print("Error: Password must contain at least one lowercase letter")
    else:
        break
#Confirm password validation
while True:
    confirm_password = input("Confirm your password: ")
    if confirm_password == "":
        print("Error: Confirm Password is required")
    elif confirm_password != password:
        print("Error: Passwords do not match")
    else:
        break
# Successful registration
print("\n" + "=" * 45)
print("       Registration Successful!")
print("=" * 45)

print(f"Username : {username}")
print(f"Age      : {age}")
print(f"Email    : {email}")
print("=" * 45)
print(f"Welcome, {username}!")