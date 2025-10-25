# Traditional if-else statement
age = 22
if age >= 18:
    print("Eligible")
else:
    print("Not eligible")

# Using ternary operator example
new_age = 18
if new_age >= 18:
    message = "Eligible"
else:
    message = "Not eligible"
message = "Eligible" if new_age >= 18 else "Not eligible"
print(message)

# Shoter ternary operator example
newer_age = 12
message_2 = "Eligible" if newer_age >= 18 else "Not eligible"
print(message_2)
