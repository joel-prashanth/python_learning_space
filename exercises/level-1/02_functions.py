def make_label(name, title="Student", shout=False):
    student_text = f"{title} {name}"
    if shout == True:
        student_text = student_text.upper()

    return student_text


label1 = make_label("Asha")
label2 = make_label("Ravi", "Mentor")
label3 = make_label("Ravi", shout=True)
print(label1)
print(label2)
print(label3)
