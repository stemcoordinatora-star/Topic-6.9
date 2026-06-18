# Dua Display Function

def show_dua(student_name, dua, meaning):
    print("----- Dua Reminder -----")
    print("Student Name:", student_name)
    print("Dua:", dua)
    print("Meaning:", meaning)
    print("May Allah increase your knowledge and help you practice it.")


name = input("Enter your name: ")

show_dua(
    name,
    "Rabbi zidni ilma",
    "O my Lord, increase me in knowledge."
)