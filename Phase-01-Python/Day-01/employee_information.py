**Problem statement**

Create a Python program that collects and displays an employee's basic information.

**Requirements**
1. Collect the employee's name.
2. Collect the employee ID.
3. Collect the employee's age.
4. Collect the employee's monthly salary.
5. Collect whether the employee is currently active.
6. Display all collected information clearly.
7. Display the salary as a yearly salary.
8. Use appropriate Python data types.

**Expected output**

===== Employee Information =====

    Employee Name   : KPS
    Employee ID     : EMP101
    Employee Age    : 22
    Monthly Salary  : ₹25000
    Yearly Salary   : ₹300000
    Active Employee : True

Restrictions
- No functions.
- No classes or objects.
- No external libraries.
- Use variables, input and type conversion.
- Do not copy solutions from the internet.



Answer

emp_name = input("Employee Name : ")
emp_id = input("Employee ID : ")
emp_age = int(input("Age : "))
emp_m_salary = int(input("Monthly Salary : ₹"))
emp_active = True

print("===== Employee Information =====")

print("Employee Name : ",emp_name)
print("Employee ID : ",emp_id)
print("Employee Age : ",emp_age)
print("Monthly Salary : ",emp_m_salary)
print("Yearly Salary : ",emp_m_salary * 12)
print("Active Employee : ",emp_active)
