from keep_watching.config import WATCHED_CSV

def main():
    with open(WATCHED_CSV, "r", encoding="utf-8") as file:
        content = file.read()

    print(content)

if __name__ == "__main__":
    main()
