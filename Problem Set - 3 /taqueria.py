menu = {
    "baja taco": 4.25,
    "burrito": 7.50,
    "bowl": 8.50,
    "nachos": 11.00,
    "quesadilla": 8.50,
    "super burrito": 8.50,
    "super quesadilla": 9.50,
    "taco": 3.00,
    "tortilla salad": 8.00
}

plus = 0

while True:
    try:
        item = input("Item: ").lower().strip()
        plus = menu[item] + plus
        print(f"Total: ${plus:.2f}")

    except KeyError:
        continue
    except EOFError:
        print()
        break
