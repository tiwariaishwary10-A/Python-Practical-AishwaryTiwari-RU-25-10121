# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 3 - Object-Oriented Programming in Python
# Question No : 3.2 - University Employee & Payroll System
#
# Concepts    : inheritance, super(), method overriding, polymorphism
"""Base class Employee with three subclasses, processed polymorphically."""


class Employee:
    """Base class."""
    employee_type = "Employee"

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        """Default behaviour: salary equals the base salary."""
        return self.base_salary

    def display_info(self):
        print(f"  ID        : {self.emp_id}")
        print(f"  Name      : {self.name}")
        print(f"  Department: {self.department}")
        print(f"  Type      : {self.employee_type}")
        print(f"  Base      : Rs. {self.base_salary:,.2f}")


class FullTimeEmployee(Employee):
    employee_type = "Full-Time"

    def __init__(self, emp_id, name, department, base_salary,
                 hra_percent=20, da_percent=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_percent = hra_percent
        self.da_percent = da_percent
        self.bonus = bonus

    def calculate_salary(self):                       # overrides Employee
        hra = self.base_salary * self.hra_percent / 100
        da = self.base_salary * self.da_percent / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):                           # overrides + extends
        super().display_info()
        print(f"  HRA / DA  : {self.hra_percent}% / {self.da_percent}%")
        print(f"  Bonus     : Rs. {self.bonus:,.2f}")
        print(f"  Net Salary: Rs. {self.calculate_salary():,.2f}")


class PartTimeEmployee(Employee):
    employee_type = "Part-Time"

    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, base_salary=0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        super().display_info()
        print(f"  Rate/Hours: Rs. {self.hourly_rate:,.2f} x {self.hours_worked} hrs")
        print(f"  Net Salary: Rs. {self.calculate_salary():,.2f}")


class Intern(Employee):
    employee_type = "Intern"

    def __init__(self, emp_id, name, department, stipend, attendance_percent):
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_percent = attendance_percent

    def calculate_salary(self):
        attendance_factor = self.attendance_percent / 100
        return self.base_salary * attendance_factor

    def display_info(self):
        super().display_info()
        print(f"  Attendance: {self.attendance_percent}%")
        print(f"  Net Stipend: Rs. {self.calculate_salary():,.2f}")


# --------------------------------------------------------------------------
# Polymorphic payroll report
# --------------------------------------------------------------------------
def payroll_report(employees):
    width = 78
    print("\n" + "=" * width)
    print("MONTHLY PAYROLL REPORT".center(width))
    print("=" * width)
    print(f"{'ID':<8}{'Name':<20}{'Department':<16}{'Type':<12}{'Net Pay (Rs.)':>16}")
    print("-" * width)

    total = 0
    subtotals = {}
    for emp in employees:                      # same call, different behaviour
        pay = emp.calculate_salary()
        print(f"{emp.emp_id:<8}{emp.name:<20}{emp.department:<16}"
              f"{emp.employee_type:<12}{pay:>16,.2f}")
        total += pay
        subtotals[emp.employee_type] = subtotals.get(emp.employee_type, 0) + pay

    print("-" * width)
    for kind, amount in subtotals.items():
        print(f"{'Subtotal - ' + kind:<56}{amount:>22,.2f}")
    print("=" * width)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<56}{total:>22,.2f}")
    print("=" * width)


# --------------------------------------------------------------------------
# Input helpers
# --------------------------------------------------------------------------
def read_float(prompt, minimum=0, maximum=None):
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("  [!] Please enter a number.")
            continue
        if value < minimum or (maximum is not None and value > maximum):
            limit = f"between {minimum} and {maximum}" if maximum is not None else f">= {minimum}"
            print(f"  [!] Value must be {limit}.")
            continue
        return value


def add_employee(employees):
    print("\n  Employee type:  1. Full-Time   2. Part-Time   3. Intern")
    kind = input("  Choose type: ").strip()
    if kind not in ("1", "2", "3"):
        print("  [!] Invalid type.")
        return

    emp_id = input("  Employee ID: ").strip().upper()
    if not emp_id or any(e.emp_id == emp_id for e in employees):
        print("  [!] ID is empty or already exists.")
        return
    name = input("  Name: ").strip() or "Unknown"
    dept = input("  Department: ").strip() or "General"

    if kind == "1":
        base = read_float("  Base salary: ")
        hra = read_float("  HRA %: ", 0, 100)
        da = read_float("  DA %: ", 0, 100)
        bonus = read_float("  Bonus amount: ")
        employees.append(FullTimeEmployee(emp_id, name, dept, base, hra, da, bonus))
    elif kind == "2":
        rate = read_float("  Hourly rate: ")
        hours = read_float("  Hours worked: ")
        employees.append(PartTimeEmployee(emp_id, name, dept, rate, hours))
    else:
        stipend = read_float("  Monthly stipend: ")
        attendance = read_float("  Attendance %: ", 0, 100)
        employees.append(Intern(emp_id, name, dept, stipend, attendance))
    print("  [OK] Employee added.")


def sample_employees():
    return [
        FullTimeEmployee("FT101", "Dr. Meera Nair", "Computer Sci", 85000, 20, 12, 10000),
        FullTimeEmployee("FT102", "Prof. R. Verma", "Mathematics", 72000, 20, 12, 5000),
        PartTimeEmployee("PT201", "Sanjay Kulkarni", "Physics", 800, 60),
        PartTimeEmployee("PT202", "Neha Joshi", "English", 650, 45),
        Intern("IN301", "Aarav Patel", "Computer Sci", 12000, 92),
        Intern("IN302", "Diya Singh", "Library", 10000, 80),
    ]


MENU = """
========= UNIVERSITY PAYROLL SYSTEM =========
  1. Generate payroll report
  2. Show detailed info of every employee
  3. Add a new employee
  0. Exit
---------------------------------------------"""


def main():
    employees = sample_employees()               # list holding MIXED object types
    print(f"{len(employees)} sample employees loaded (Full-Time, Part-Time and Intern).")

    while True:
        print(MENU)
        choice = input("Choice: ").strip()
        if choice == "1":
            payroll_report(employees)
        elif choice == "2":
            for emp in employees:
                print()
                emp.display_info()                # polymorphic call
        elif choice == "3":
            add_employee(employees)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  [!] Invalid choice.")


if __name__ == "__main__":
    main()
