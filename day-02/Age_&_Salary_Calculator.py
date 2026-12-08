CURRENT_YEAR = 2026

print("=" * 45)
print("       AGE & SALARY CALCULATOR")
print("=" * 45)

name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))

age = CURRENT_YEAR - birth_year
print(f"\nHello, {name}!")
print(f"Your age: {age}")
print(f"Age after 5 years: {age + 5}")
print("=" * 45)

salary = float(input("Enter your monthly salary: "))
expenses = float(input("Enter monthly expenses: "))

savings = salary - expenses
print(f"\nMonthly savings: {savings:.2f}")
print(f"Yearly salary: {salary * 12:.2f}")
print(f"Yearly savings: {savings * 12:.2f}")
print(f"Savings rate: {savings / salary * 100:.2f}%")
print("=" * 45)