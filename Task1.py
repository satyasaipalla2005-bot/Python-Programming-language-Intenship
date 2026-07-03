# ===========================
# Task 1 - Core Python Challenges
# ===========================

# 1. Sum of Two Numbers
print("1. Sum of Two Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)

print("\n------------------------")

# 2. Odd or Even Checker
print("2. Odd or Even")
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

print("\n------------------------")

# 3. Factorial Calculation
print("3. Factorial")
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Factorial =", fact)

print("\n------------------------")

# 4. Fibonacci Sequence
print("4. Fibonacci Series")
terms = int(input("Enter number of terms: "))
a, b = 0, 1
for i in range(terms):
    print(a, end=" ")
    a, b = b, a + b

print("\n\n------------------------")

# 5. String Reverse
print("5. Reverse String")
text = input("Enter a string: ")
print("Reversed String:", text[::-1])

print("\n------------------------")

# 6. Palindrome Check
print("6. Palindrome Check")
word = input("Enter a word: ")
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")

print("\n------------------------")

# 7. Leap Year Check
print("7. Leap Year")
year = int(input("Enter year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

print("\n------------------------")

# 8. Armstrong Number
print("8. Armstrong Number")
num = int(input("Enter a number: "))
order = len(str(num))
sum_val = sum(int(digit) ** order for digit in str(num))

if num == sum_val:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")