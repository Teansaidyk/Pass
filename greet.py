def greet(name=""):
    return f"Привет, {name or 'гость'}!"

print(greet("Иван"))
print(greet(""))
