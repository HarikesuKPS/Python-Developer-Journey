# Day 02 — Employee Salary Calculator

## Objective

Build a Python program that calculates an employee's performance bonus and final monthly salary based on their performance score.

## Requirements

### 1. Collect Employee Information

Get the following details from the user:

- Employee Name
- Monthly Salary
- Performance Score (0–100)

### 2. Bonus Calculation Rules

| Performance Score | Bonus Percentage |
|---|---:|
| 90–100 | 20% |
| 75–89 | 10% |
| 50–74 | 5% |
| Below 50 | 0% |

### 3. Validation

- Reject performance scores below 0.
- Reject performance scores above 100.

### 4. Salary Calculation

Calculate:

- Bonus Amount
- Final Monthly Salary

**Formula:**

Bonus Amount = Monthly Salary × Bonus Percentage

Final Salary = Monthly Salary + Bonus Amount

### 5. Expected Output

Display:

- Employee Name
- Monthly Salary
- Performance Score
- Bonus Percentage
- Bonus Amount
- Final Monthly Salary

## Restrictions

- Use variables.
- Use `input()` and type conversion.
- Use `if`, `elif`, and `else`.
- Do not use functions, loops, classes, or external libraries.

## Python Solution

[View Python Solution](./solution.py)

**Status:** Exercise completed. GitHub solution upload pending.
