def read_total(path):

    total = 0

    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                try:
                    total += int(line)
                except ValueError:
                    pass

        return total

    except FileNotFoundError:
        return 0


print(read_total("./numbers.txt"))
