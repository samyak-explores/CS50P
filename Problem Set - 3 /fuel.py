while True:
    try:
        a, b = input("Fraction: ").split('/')

        a, b = int(a), int(b)

        op = (a/b)*100

        if 0 <= op <= 1:
            print("E")
        elif 99 <= op <= 100:
            print("F")
        elif op < 0:
            continue
        elif op > 100:
            continue
        else:
            print(f"{round(op)}%")
        break

    except ValueError:
        pass

    except ZeroDivisionError:
        pass
