import re

def find_hashtags(text: str) -> str:
    pattern = r"#\w+" 
    result = re.findall(pattern, text)
    return result

def main():
    text =  "На уроці ми вивчаємо #Python, #regex та #programming."
    print(find_hashtags(text))

if __name__ == "__main__":
    main()