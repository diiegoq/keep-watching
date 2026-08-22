import csv
from keep_watching.config import WATCHED_CSV

def main():
    with open(WATCHED_CSV, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter=",")
        for row in reader:
            print(row["Date"], row["Name"], row["Year"])

if __name__ == "__main__":
    main()
