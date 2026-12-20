# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 3
# Question : 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<16}{self.department:<12}"
                f"{self.__class__.__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100          # attendance factor
        return self.base_salary * factor


def payroll_report(employees):
    print("\n" + "=" * 68)
    print(f"{'ID':<6}{'Name':<16}{'Dept':<12}{'Type':<18}{'Salary (Rs.)':>12}")
    print("=" * 68)
    total = 0
    for emp in employees:                 # polymorphic call
        salary = emp.calculate_salary()
        total += salary
        print(emp.display_info() + f"{salary:>12,.2f}")
    print("-" * 68)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<52}{total:>12,.2f}")


def main():
    employees = [
        FullTimeEmployee(101, "Dr. Neha Joshi", "Computer", 65000, 25, 12, 6000),
        FullTimeEmployee(102, "Prof. Sandeep", "Maths", 52000, 20, 10, 3500),
        PartTimeEmployee(201, "Karan Thakur", "Physics", 550, 72),
        PartTimeEmployee(202, "Ritu Sahu", "English", 400, 90),
        Intern(301, "Yash Patel", "Computer", 9000, 85),
        Intern(302, "Divya Soni", "Maths", 7500, 95),
    ]
    print("Add more employees? (y/n)")
    while input("> ").strip().lower() == "y":
        try:
            kind = input("Type (1=FullTime 2=PartTime 3=Intern): ").strip()
            eid, name, dept = int(input("ID: ")), input("Name: "), input("Dept: ")
            if kind == "1":
                employees.append(FullTimeEmployee(eid, name, dept,
                                 float(input("Base: ")), float(input("HRA %: ")),
                                 float(input("DA %: ")), float(input("Bonus: "))))
            elif kind == "2":
                employees.append(PartTimeEmployee(eid, name, dept,
                                 float(input("Hourly rate: ")), float(input("Hours: "))))
            elif kind == "3":
                employees.append(Intern(eid, name, dept,
                                 float(input("Stipend: ")), float(input("Attendance %: "))))
            else:
                print("Invalid type.")
        except ValueError:
            print("Invalid number entered, employee not added.")
        print("Add another? (y/n)")
    payroll_report(employees)


if __name__ == "__main__":
    main()
