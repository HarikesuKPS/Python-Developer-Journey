# input from user :
emp_name = input("Enter Your Name : ")
emp_salary = int(input("Enter your Monthly Salary : "))
emp_score = int(input("Enter Your Performance score (0-100): "))

# Bonus Calculations :
if emp_score >= 0 and emp_score <= 100 :
  if emp_score >= 90 :
    print()
    print("===== Employee Salary Calculator =====")
    print(f'Employee Name : {emp_name} \nMonthly Salary : ₹{emp_salary} \nPerformance Score : {emp_score}')
    bonus_cal = emp_salary / 100 * 20
    print(f'Bonus Percentage : 20% \nBonus Amount : ₹{bonus_cal} \nFinal Salary : ₹{emp_salary + bonus_cal}')

  elif emp_score >= 75 and emp_score <= 89 :
    print()
    print("===== Employee Salary Calculator =====")
    print(f'Employee Name : {emp_name} \nMonthly Salary : ₹{emp_salary} \nPerformance Score : {emp_score}')
    bonus_cal = emp_salary / 100 * 10
    print(f'Bonus Percentage : 10% \nBonus Amount : ₹{bonus_cal} \nFinal Salary : ₹{emp_salary + bonus_cal}')

  elif emp_score >= 50 and emp_score <= 74:
    print()
    print("===== Employee Salary Calculator =====")
    print(f'Employee Name : {emp_name} \nMonthly Salary : ₹{emp_salary} \nPerformance Score : {emp_score}')
    bonus_cal = emp_salary / 100 * 5
    print(f'Bonus Percentage : 5% \nBonus Amount : ₹{bonus_cal} \nFinal Salary : ₹{emp_salary + bonus_cal}')

  elif emp_score < 50 :
    print("No Bonus For You !")

else :
  print("Your Entered Wrong Score ....")

