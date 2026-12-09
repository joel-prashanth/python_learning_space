def compare_classes(a_students, b_students):
    a_set = set(a_students)
    b_set = set(b_students)
    only_a = a_set - b_set
    in_both = a_set & b_set
    return len(a_set), sorted(in_both), sorted(only_a)


print(compare_classes(["Asha", "Ravi", "Asha", "Meena"], ["Ravi", "Kiran"]))
