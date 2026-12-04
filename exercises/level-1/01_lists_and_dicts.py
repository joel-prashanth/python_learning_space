def make_student(name, scores):

    student = {"name": name, "scores": scores}
    student["count"] = len(scores)

    if not scores:
        student["first"] = None
    else:
        student["first"] = scores[0]

    return student


print(make_student("Asha", [80, 90]))
print(make_student("Ravi", []))
