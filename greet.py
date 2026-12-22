def greet(name: str = "") -> str:
    clean_name = name.strip() if name else ""
    if not clean_name:
        return "Привет, гость!"
    return f"Привет, {clean_name}!"
