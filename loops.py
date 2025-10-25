# Using a for loop to iterate over a range of numbers
for number in range(3):
    print("Attempt", number + 1, (number + 1) * ".")

# Specifying start and end values
for number in range(1, 4):
    print("Attempt", number, (number + 1) * ".")

# Using a step value
for number in range(1, 10, 2):
    print("Attempt", number, (number + 1) * ".")

# Using a for-else construct
success = True
for number in range(3):
    print("Attempt")
    if success:
        print("Successful")
        break
else:
    print("Attempted 3 times and failed")

# Nested loops example
for x in range(5):
    for y in range(3):
        print(f"({x}, {y})")

# Iterable
for x in "Python":
    print(x)

for x in [1, 2, 3, 4]:
    print(x)

# While loop example
number = 100
while number > 0:
    print(number)
    number //= 2  # Integer division by 2

# Echo program using while loop
command = ""
while command.lower() != "quit":
    command = input(">")
    print("ECHO", command)

# Infinite loop example (commented out to prevent execution)
while True:
    command = input(">")
