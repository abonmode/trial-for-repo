# obtained mark = 55 (60)
# grading system = A (50-60), B (40-50), C (30-40), D (<30)


def find_grade():
    obtained_mark = int(input("Enter your mark: "))

    if obtained_mark >= 50:
        print("Grade A")
    elif obtained_mark >= 40:
        print("Grade B")
    elif obtained_mark >= 30:
        print("Grade C")
    else:
        print("Grade D")


course = input("Enter your course/subject: ")

if course == "science" or "computer science" or "commerce":
    find_grade()
elif course == "computer science":
    find_grade()
else:
    print("Retry!!")
