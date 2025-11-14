# -------------------------------
# 1. Hello World
# -------------------------------
print("\n--- 1. Hello World ---")
print("Hello, World!")


# -------------------------------
# 2. Input From User
# -------------------------------
print("\n--- 2. User Input ---")
name = input("Enter your name: ")
print("Hello,", name)


# -------------------------------
# 3. Simple Calculator
# -------------------------------
print("\n--- 3. Simple Calculator ---")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", a + b)
print("Difference =", a - b)
print("Product =", a * b)
print("Quotient =", a / b)


# -------------------------------
# 4. Even or Odd
# -------------------------------
print("\n--- 4. Even or Odd ---")
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# -------------------------------
# 5. Loop Example
# -------------------------------
print("\n--- 5. Loop Example ---")
for i in range(1, 6):
    print("Number:", i)


# -------------------------------
# 6. List Example
# -------------------------------
print("\n--- 6. List Example ---")
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit)


# -------------------------------
# 7. Function Example
# -------------------------------
print("\n--- 7. Function Example ---")
def greet(name):
    return "Hello " + name

print(greet(name))


# -------------------------------
# 8. Dictionary Example
# -------------------------------
print("\n--- 8. Dictionary Example ---")
student = {
    "name": "Ali",
    "age": 20,
    "grade": "A"
}

print("Student Name:", student["name"])
print("Student Grade:", student["grade"])


# -------------------------------
# 9. Random Number
# -------------------------------
print("\n--- 9. Random Number ---")
import random
number = random.randint(1, 10)
print("Random number:", number)


# -------------------------------
# 10. File Writing & Reading
# -------------------------------
print("\n--- 10. File Write & Read ---")
with open("demo.txt", "w") as file:
    file.write("Hello from Python!")

with open("demo.txt", "r") as file:
    print(file.read())
