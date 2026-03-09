import re

class EmployeeValidator:

    def validate_name(self, name):
        pattern = r"^[A-Za-z ]+$"
        return re.match(pattern, name)

    def validate_email(self, email):
        pattern = r"^[a-zA-Z0-9._%+-]+@gmail\.com$"
        return re.match(pattern, email)

    def validate_phone(self, phone): 
        pattern = r"^[6-9]\d{9}$"
        return re.match(pattern, phone)

    def validate_empid(self, empid):
        pattern = r"^EMP\d{3}$"
        return re.match(pattern, empid)

    def validate_salary(self, salary):
        return salary > 0


validator = EmployeeValidator()

name = input("Enter Employee Name: ")
email = input("Enter Email: ")
phone = input("Enter Phone Number: ")
empid = input("Enter Employee ID: ")
salary = float(input("Enter Salary: "))


if not validator.validate_name(name):
    print("Invalid Name")

elif not validator.validate_email(email):
    print("Invalid Email")

elif not validator.validate_phone(phone):
    print("Invalid Phone Number")

elif not validator.validate_empid(empid):
    print("Invalid Employee ID")

elif not validator.validate_salary(salary):
    print("Invalid Salary")

else:
    print("\nEmployee Details Validated Successfully!")