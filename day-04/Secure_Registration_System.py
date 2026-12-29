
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

#Email validation
while True:
    email = input("Enter your email: ").strip()
    if email == "":
       print("Error: Email is required")
    elif "@" not in email:
       print("Error: Please enter a valid email address")
    elif "." not in email:
        print("Error: Please enter a valid email address")
    else:
        break
#Password validation
while True:
    password = input("Enter your password: ").strip()
    if password == "":
        print("Error: Password is required")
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
    confirm_password = input("Confirm your password: ").strip()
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
print(f"Password : {'*' * len(password)}")
print("=" * 45)
