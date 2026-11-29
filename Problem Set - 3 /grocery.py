items = {}

while True:
    try:
        item = input("").upper().strip()

        if item in items:
            items[item] += 1
        else:
            items[item] = 1
    except EOFError:
        break

for i in sorted(items):
    print(items[i], i)
