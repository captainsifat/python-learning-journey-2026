# age=17
# has_id=True
# if age >=18:
#     if has_id:
#         print("Entry Allowed")
#     else: 
#         print("Please show your ID")
# else:
#     print("Too young")

# age_text=input("Enter your age: ").strip()
# age=int(age_text)
# print(f"{age}")

# age_text=input("Age: ").strip()

# if age_text.isdigit():
#     age=int(age_text)
#     if 1<=age<=120:
#         print("Valid age")
#     else:
#         print("Age must be between 1 and 120")
# else:
#     print("Please enter digits only")

# name_text=input("Enter your name: ").strip()
# if name_text.isalpha():
#     name=name_text
#     print(f"Hello, {name}")
# else:
#     print("Please enter letters only")

# number_text=input("Enter a number: ").strip()
# if number_text.isdigit():
#     number=int(number_text)
#     if number%2==0:
#         print(f"{number} is an even number")
#     else:
#         print(f"{number} is an odd number")
# else:
#     print("Please enter digits only")

# Email_text=input("Enter your email: ").strip()
# if "@" in Email_text and "." in Email_text:
#     Email=Email_text
#     print("Valid Email")
# else:
#     print("Invalid Email")

Text=input("Do You Agree? (yes/no): ").strip().lower()
print(f"You entered: {Text}")