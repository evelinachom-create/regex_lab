import re

def hide_phone(text: str) -> str:
    pattern = r"\d{3}-\d{3}-\d{2}-\d{2}"
    result = re.sub(pattern, "XXX-XXX-XX-XX", text)
    return result

def main():
    text = "Контакти: 067-123-45-67 або 050-987-65-43"
    print(hide_phone(text))

if __name__ == "__main__":
    main()


