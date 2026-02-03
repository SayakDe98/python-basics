print("hello world")
x = 1
y = 2.3

isActive = True
print(x, y, isActive)

name = input("What is your name?")
print("my name is: ", name)

age = input("what is your age?")
age = int(age)
print("Age is: ", age)
a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a ** b) # exponent
print(a // b) # floor division

age = 15

if age < 18: 
    print("Not eligible to vote")
else:
    print("Eligible to vote")

for i in range(5):
    print(i)

count = 0
while count < 5:
    print(count)
    count += 1
def greet(name):
    return f"Hello, {name}"

print(greet("Sayak"))

fruits = ["apple", "banana", "cherry"]
print(fruits)

person = {"name": "Sayak", "age": 27}
print(person)
