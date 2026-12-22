# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 1
# Question No: 1.3
# Program: Immutable Student Gradebook Analytics

SUBJECTS = ("Maths", "Physics", "Chemistry", "English")
GRADE_BANDS = ((90, "A"), (75, "B"), (60, "C"), (40, "D"))
PASS_MARK = 40


def read_int(prompt, minimum, maximum):
    """Read an integer within [minimum, maximum] with validation."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input: enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Invalid input: value must be between {minimum} and {maximum}.")


def letter_grade(percentage):
    for threshold, grade in GRADE_BANDS:
        if percentage >= threshold:
            return grade
    return "F"


def main():
    n = read_int("Number of students: ", 1, 1000)

    # Input: nested tuple of tuples -> (roll_no, name, (m1, m2, m3, m4))
    students = []
    for i in range(1, n + 1):
        print(f"\nStudent {i}:")
        roll = input("  Roll number: ").strip()
        name = input("  Name: ").strip()
        marks = tuple(
            read_int(f"  Marks in {subject} (0-100): ", 0, 100)
            for subject in SUBJECTS
        )
        students.append((roll, name, marks))
    students = tuple(students)

    # Records: (roll, name, total, percentage, grade, passed_all)
    records = []
    for roll, name, (m1, m2, m3, m4) in students:
        total = m1 + m2 + m3 + m4
        percentage = total / len(SUBJECTS)
        passed_all = min(m1, m2, m3, m4) >= PASS_MARK
        records.append((roll, name, total, percentage, letter_grade(percentage), passed_all))
    records = tuple(records)

    # Report
    print("\n" + "=" * 70)
    print(f"{'Roll':<10}{'Name':<20}{'Total':>8}{'Percent':>10}{'Grade':>8}{'Pass all':>12}")
    print("-" * 70)
    for roll, name, total, pct, grade, passed in records:
        status = "Yes" if passed else "No"
        print(f"{roll:<10}{name:<20}{total:>8}{pct:>9.2f}%{grade:>8}{status:>12}")
    print("=" * 70)

    topper = max(records, key=lambda r: r[2])
    lowest = min(records, key=lambda r: r[2])
    print(f"Class topper : {topper[1]} ({topper[2]} marks, {topper[3]:.2f}%)")
    print(f"Lowest scorer: {lowest[1]} ({lowest[2]} marks, {lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for index, subject in enumerate(SUBJECTS):
        average = sum(student[2][index] for student in students) / n
        print(f"  {subject:<10}: {average:.2f}")

    passing_all = 0
    for *_, passed in records:
        if passed:
            passing_all += 1
    print(f"\nStudents passing all subjects: {passing_all} of {n}")

    ranked = tuple(
        name for _, name, _, _, _, _ in sorted(records, key=lambda r: r[3], reverse=True)
    )
    print(f"Ranked by percentage: {ranked}")


if __name__ == "__main__":
    main()
