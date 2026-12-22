# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 3
# Question No: 3.2
# Program: University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        """Monthly pay for a base employee."""
        return self.base_salary

    def display_info(self):
        print(f"ID: {self.emp_id} | Name: {self.name} | Dept: {self.department}")


class FullTimeEmployee(Employee):
    HRA_PERCENT = 20
    DA_PERCENT = 10

    def __init__(self, emp_id, name, department, base_salary, monthly_bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.monthly_bonus = float(monthly_bonus)

    def calculate_salary(self):
        hra = self.base_salary * self.HRA_PERCENT / 100
        da = self.base_salary * self.DA_PERCENT / 100
        return self.base_salary + hra + da + self.monthly_bonus

    def display_info(self):
        super().display_info()
        print(f"  Full-time | HRA {self.HRA_PERCENT}% | DA {self.DA_PERCENT}% | Bonus {self.monthly_bonus:,.2f}")


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"  Part-time | Rate {self.hourly_rate:,.2f}/hr | Hours {self.hours_worked}")


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, working_days, days_present):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.working_days = int(working_days)
        self.days_present = int(days_present)

    def calculate_salary(self):
        attendance_factor = self.days_present / self.working_days
        return self.base_salary * attendance_factor

    def display_info(self):
        super().display_info()
        print(f"  Intern | Stipend {self.base_salary:,.2f} | Attendance {self.days_present}/{self.working_days}")


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


def read_number(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Enter a valid number.")
            continue
        if value >= minimum:
            return value
        print(f"Value must be at least {minimum}.")


def payroll_report(employees):
    """Polymorphic report: each object computes its own salary."""
    print("\n" + "=" * 74)
    print(f"{'ID':<8}{'Name':<18}{'Type':<18}{'Monthly Pay':>16}")
    print("-" * 74)
    total = 0.0
    for employee in employees:
        pay = employee.calculate_salary()
        total += pay
        print(f"{employee.emp_id:<8}{employee.name:<18}{type(employee).__name__:<18}{pay:>16,.2f}")
    print("-" * 74)
    print(f"{'Total monthly expenditure':<44}{total:>30,.2f}")
    print("=" * 74)


def main():
    employees = []
    while True:
        print("\n========== University Payroll System ==========")
        print("1. Add full-time employee")
        print("2. Add part-time employee")
        print("3. Add intern")
        print("4. Show employee details")
        print("5. Generate monthly payroll report")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            emp_id = read_text("Employee ID: ")
            name = read_text("Name: ")
            dept = read_text("Department: ")
            base = read_number("Base salary: ")
            bonus = read_number("Monthly bonus: ")
            employees.append(FullTimeEmployee(emp_id, name, dept, base, bonus))
            print("Full-time employee added.")
        elif choice == "2":
            emp_id = read_text("Employee ID: ")
            name = read_text("Name: ")
            dept = read_text("Department: ")
            rate = read_number("Hourly rate: ")
            hours = read_number("Hours worked this month: ")
            employees.append(PartTimeEmployee(emp_id, name, dept, rate, hours))
            print("Part-time employee added.")
        elif choice == "3":
            emp_id = read_text("Employee ID: ")
            name = read_text("Name: ")
            dept = read_text("Department: ")
            stipend = read_number("Monthly stipend: ")
            working = read_number("Working days in month (min 1): ", minimum=1)
            present = read_number("Days present: ")
            if present > working:
                print("Days present cannot exceed working days.")
                continue
            employees.append(Intern(emp_id, name, dept, stipend, working, present))
            print("Intern added.")
        elif choice == "4":
            if not employees:
                print("No employees yet.")
            for employee in employees:
                employee.display_info()
        elif choice == "5":
            if not employees:
                print("No employees to report.")
            else:
                payroll_report(employees)
        elif choice == "0":
            print("Exiting payroll system.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
