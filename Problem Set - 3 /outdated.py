months = ["January", "February", "March", "April", "May", "June","July","August", "September", "October", "November", "December"]

def main():
    while True:
        try:
            raw_date = input("Date: ").strip()
            y, m, d = parse_date(raw_date)
            print(f"{y:04}-{m:02}-{d:02}")
            break
        except ValueError:
            continue
        except EOFError:
            print()
            break

def parse_date(raw_date):
    if "," in raw_date:
        x, y = raw_date.split(",")
        n, d = x.split()
        m = months.index(n.title())
        y, m, d = int(y), int(m)+1, int(d)

    elif "/" in raw_date:
        m, d, y = raw_date.split("/")
        y, m, d = int(y), int(m), int(d)

    else:
        raise ValueError("Invalid date format")

    if not (1 <= m <= 12 and 1 <= d <= 31 and y >= 0):
        raise ValueError("Date out of range")

    return y, m, d

main()
