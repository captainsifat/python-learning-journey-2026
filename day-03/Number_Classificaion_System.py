print("=" * 45)
print("       NUMBER CLASSIFICATION SYSTEM")
print("=" * 45)
number = int(input("Enter a number: "))
if number >0:
    print("Sign: Positive")
elif number <0:
    print("Sign: Negative")
else:
    print("Zero")

if number %2 == 0:
    print("Type: Even")
else:
    print("Type: Odd")

if number % 5 == 0:
    print("Divisible by 5: Yes")
else:
    print("Divisible by 5: No")

if number >0 and number <101:   
    print("Between 1 and 100: Yes")
else:
    print("Between 1 and 100: No")

if number >=0 and number <10:
    print("Size: Single-digit")
elif number >=10 and number <100:
    print("Size: Double-digit")
elif number >=100 and number <1000:
    print("Size: Three-digit")
else:
    print("Size: More than three-digit")
print("=" * 45)

print("=" * 45)
