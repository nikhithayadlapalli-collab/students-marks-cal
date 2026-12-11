def calculate_grade(percentage):
    if percentage >= 90:
        return "O (Outstanding)"
    elif percentage >= 80:
        return "A+ (Excellent)"
    elif percentage >= 70:
        return "A (Very Good)"
    elif percentage >= 60:
        return "B+ (Good)"
    elif percentage >= 50:
        return "B (Above Average)"
    elif percentage >= 40:
        return "P (Pass)"
    else:
        return "F (Fail)"

def main():
    print("=== Student Marks & Performance Calculator ===")
    student_name = input("Enter Student Name: ").strip()
    roll_no = input("Enter Roll Number: ").strip()

    try:
        num_subjects = int(input("Enter number of subjects: "))
        if num_subjects <= 0:
            print("Number of subjects must be greater than 0.")
            return
    except ValueError:
        print("Invalid input. Enter an integer.")
        return

    subjects = {}
    for i in range(1, num_subjects + 1):
        sub_name = input(f"Enter Subject {i} Name: ").strip()
        while True:
            try:
                mark = float(input(f"Enter marks for {sub_name} (out of 100): "))
                if 0 <= mark <= 100:
                    subjects[sub_name] = mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total_marks = sum(subjects.values())
    max_marks = num_subjects * 100
    average_marks = total_marks / num_subjects
    percentage = (total_marks / max_marks) * 100
    highest_sub = max(subjects, key=subjects.get)
    lowest_sub = min(subjects, key=subjects.get)
    grade = calculate_grade(percentage)

    print("\n" + "=" * 45)
    print(f"REPORT CARD: {student_name} ({roll_no})")
    print("=" * 45)
    for sub, mark in subjects.items():
        status = "PASS" if mark >= 40 else "FAIL"
        print(f"{sub:<22}: {mark:>6.2f} / 100 [{status}]")
    print("-" * 45)
    print(f"Total Marks    : {total_marks:.2f} / {max_marks}")
    print(f"Average Marks  : {average_marks:.2f}")
    print(f"Percentage     : {percentage:.2f}%")
    print(f"Overall Grade  : {grade}")
    print(f"Highest Score  : {highest_sub} ({subjects[highest_sub]:.2f})")
    print(f"Lowest Score   : {lowest_sub} ({subjects[lowest_sub]:.2f})")
    print("=" * 45)

if __name__ == "__main__":
    main()
