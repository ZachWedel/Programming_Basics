def new_greet(name):
    print(f"Hello {name}")

# 1- Peform a task
# 2- Return a value


def get_greeting(name):
    return f"Hello {name}"


message = get_greeting("John")
file = open("doc.txt", "w")
file.write(message)
