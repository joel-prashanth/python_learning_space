def summarise(marks):
    counts = {"Distinction": 0, "Pass": 0, "Fail": 0}

    for mark in marks:
        if mark >= 75:
            counts["Distinction"] += 1
        elif mark >= 40:
            counts["Pass"] += 1
        else:
            counts["Fail"] += 1

    return counts


print(summarise([80, 55, 30, 75, 40]))
