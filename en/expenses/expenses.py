import csv
import sys
from collections import defaultdict

CATEGORIES = {"supermarket": "Food", "petrol": "Car"}

def to_cents(text):
    """'-1.012,40' -> -101240"""
    whole, _, decimals = text.replace(".", "").partition(",")
    return int(whole + decimals.ljust(2, "0"))

def category(description):
    for word, name in CATEGORIES.items():
        if word in description.lower():
            return name
    return "Unclassified"

def summary(rows):
    total = defaultdict(int)
    for row in rows:
        amount = to_cents(row["amount"])
        if amount < 0:
            total[category(row["description"])] -= amount
    return dict(total)

if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8", newline="") as file:
        expenses = summary(csv.DictReader(file, delimiter=";"))
    for name, cents in sorted(expenses.items(), key=lambda e: -e[1]):
        print(f"{name:<16}{cents / 100:>10.2f} €")
