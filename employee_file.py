
# Employee Data Analysis - Basic Python Project

employees = [
    {"name": "Rahul", "department": "IT", "salary": 50000},
    {"name": "Priya", "department": "HR", "salary": 40000},
    {"name": "Amit", "department": "IT", "salary": 65000},
    {"name": "Sneha", "department": "Finance", "salary": 55000},
    {"name": "Vikas", "department": "IT", "salary": 45000},
]

# 1. Display all employees
print("Employee Details:")
for employee in employees:
    print(employee)

# 2. Calculate total employees
total_employees = len(employees)
print("\nTotal Employees:", total_employees)

# 3. Calculate average salary
total_salary = sum(employee["salary"] for employee in employees)
average_salary = total_salary / total_employees

print("Average Salary:", average_salary)

# 4. Find employees earning more than 50,000
high_salary_employees = [
    employee
    for employee in employees
    if employee["salary"] > 50000
]

print("\nEmployees earning more than 50000:")
for employee in high_salary_employees:
    print(employee["name"], employee["salary"])

# 5. Find the highest-paid employee
highest_paid_employee = max(employees, key=lambda employee: employee["salary"])

print("\nHighest Paid Employee:")
print(highest_paid_employee)

# 6. Count employees department-wise
department_count = {}

for employee in employees:
    department = employee["department"]
    department_count[department] = department_count.get(department, 0) + 1

print("\nDepartment-wise Employee Count:")
for department, count in department_count.items():
    print(department, ":", count)
print("finished")    
