print("=" * 45)
print("       NUMBER CLASSIFICATION SYSTEM")
print("=" * 45)

number = int(input("Enter a number: "))
print(f"\nNumber: {number}")

if number > 0:
    sign = "Positive"
elif number < 0:
    sign = "Negative"
else:
    sign = "Zero"
print(f"Sign: {sign}")

if number % 2 == 0:
    number_type = "Even"
else:
    number_type = "Odd"
print(f"Type: {number_type}")

if number % 5 == 0:
    print("Divisible by 5: Yes")
else:
    print("Divisible by 5: No")

if 1 <= number <= 100:
    print("Between 1 and 100: Yes")
else:
    print("Between 1 and 100: No")

size_number = abs(number)

if size_number < 10:
    size = "Single-digit"
elif size_number < 100:
    size = "Double-digit"
elif size_number < 1000:
    size = "Three-digit"
else:
    size = "More than three-digit"
print(f"Size: {size}")

print("=" * 45)
if number == 0:
    print("0 is zero, an even number.")
else:
    print(f"{number} is a {sign.lower()} {number_type.lower()} number ({size.lower()}).")
print("=" * 45)