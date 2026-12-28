
# Microsoft Imagine Cup - Day 4
# Conditional Statements and Loops

print("=== DAY 4 PYTHON EXERCISES ===")

# Exercise 1: Check Pass or Fail
print("\n1. PASS OR FAIL")
marks = int(input("Enter your marks: "))

if marks >= 40:
    print("Result: Pass")
else:
    print("Result: Fail")


# Exercise 2: Check Even or Odd
print("\n2. EVEN OR ODD")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Exercise 3: Find the Largest Number
print("\n3. LARGEST NUMBER")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest number:", a)
elif b > a:
    print("Largest number:", b)
else:
    print("Both numbers are equal")


# Exercise 4: Print Numbers Using Loop
print("\n4. PRINT NUMBERS")
for i in range(1, 6):
    print(i)


# Exercise 5: Calculate Total of Five Numbers
print("\n5. TOTAL OF FIVE NUMBERS")
total = 0

for i in range(1, 6):
    number = int(input("Enter number: "))
    total = total + number

print("Total =", total)

print("\n=== ALL EXERCISES COMPLETED ===")
