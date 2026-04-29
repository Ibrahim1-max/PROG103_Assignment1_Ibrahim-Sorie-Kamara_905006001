#Student Record Management System

def calculate_grade(score):
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 45:
        return "D"
    else:
        return "F"


def display_students(students):
    if len(students) == 0:
        print("\nNo student records available.\n")
        return

    print("\n--- Student Records ---")
    print("{:<15} {:<10} {:<10}".format("Name", "Score", "Grade"))
    print("-" * 35)

    for student in students:
        print("{:<15} {:<10} {:<10}".format(
            student["name"],
            student["score"],
            student["grade"]
        ))
    print()


def calculate_average(students):
    if len(students) == 0:
        return 0

    total = 0
    for student in students:
        total += student["score"]

    return total / len(students)


def main():
    students = []

    while True:
        print("===== Student Record System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Show Average Score")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":

            # Name validation
            while True:
                name = input("Enter student name: ")
                if name.replace(" ", "").isalpha():
                    break
                else:
                    print("Invalid name. Try again.\n")

            # Score validation
            while True:
                try:
                    score = float(input("Enter student score: "))
                    if 0 <= score <= 100:
                        break
                    else:
                        print("Score must be between 0 and 100.\n")
                except:
                    print("Invalid input. Enter a number.\n")

            grade = calculate_grade(score)

            student = {
                "name": name,
                "score": score,
                "grade": grade
            }

            students.append(student)
            print("Student added successfully!\n")

        elif choice == "2":
            display_students(students)

        elif choice == "3":
            avg = calculate_average(students)
            print(f"\nAverage Score: {avg:.2f}\n")

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.\n")

#Run program
main()