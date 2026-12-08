# Day 2: Age & Salary Calculator

A beginner Python program that calculates a person's age and monthly and yearly savings from the details they enter.

## What it does

- Asks for the user's name and birth year, then shows their current age and their age after 5 years.
- Asks for monthly salary and monthly expenses, then shows monthly savings, yearly salary, yearly savings and savings rate.

## Concepts used

- `print()` and `input()`
- Variables
- Type conversion with `int()` and `float()`
- Arithmetic operators (`+`, `-`, `*`, `/`)
- f-strings with number formatting (`:.2f`)
- String repetition (`"=" * 45`)

## How to run

Make sure Python is installed, then run this in a terminal:

```bash
python day2_calculator.py
```

## Example output

```text
=============================================
       AGE & SALARY CALCULATOR
=============================================
Enter your name: Khalid
Enter your birth year: 1994

Hello Khalid!
Your age: 32
Age after 5 years: 37
=============================================
Enter your monthly salary: 2500
Enter monthly expenses: 1800

Your monthly savings: 700.00
Your yearly salary: 30000.00
Your yearly savings: 8400.00
Your savings rate: 28.00%
=============================================
```

## Known limitation

If the monthly salary is 0, the program crashes with a `ZeroDivisionError`. I will fix this on Day 11 when I learn exception handling.
