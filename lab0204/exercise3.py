import re

def find_short_words(text, n):
    pattern = fr"\b[а-яА-ЯіїєґІЇЄҐ]{{{n}}}\b"
    result = re.findall(pattern, text)
    return result

def main():
    text = "кіт пес лис вовк сова"
    n = 3
    print(find_short_words(text, n))

if __name__ == "__main__":
    main()


