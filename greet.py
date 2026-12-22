def greet(name: str = "") -> str:
  return f"Привет, {name.strip() or 'гость'}!"


print(greet("Иван"))
print(greet(""))
