import pandas as pd
from sympy import false

# Read CSV
#df = pd.read_csv("employees.csv")
# Read Excel
#df = pd.read_excel("employees.xlsx")
# Save as CSV
#df.to_csv("output.csv", index=False)
# Save as Excel
#df.to_excel("output.xlsx", index=False)

#Your exercise
#1. Create a small employee DataFrame with at least five records.
data = {
    "employee": ["Arun", "Rahul", "Priya", "Kumar", "Divya"],
    "department": ["IT", "HR", "IT", "Finance", "HR"],
    "salary": [45000, 35000, 55000, 60000, 40000],
    "experience": [4, 2, 6, 8, 3]
}
df = pd.DataFrame(data)
#2. Save it as employees.csv.
df.to_csv("New_employee.csv", index=False)
#3. Read the CSV file into a new DataFrame called df_csv.
df_csv=pd.read_csv("New_employee.csv")
#4. Save it as employees.xlsx.
df_csv.to_excel("New_employee.xlsx", index=False)
#5. Read the Excel file into df_excel.
df_excel=pd.read_excel("New_employee.xlsx")
#6. Print df_csv.equals(df_excel) and explain the result.
print(df_csv.equals(df_excel))

print("#Final")
data = {
    "employee": ["Arun", "Rahul", "Priya", "Kumar", "Divya", "Suresh", "Meena"],
    "department": ["IT", "HR", "IT", "Finance", "HR", "Finance", "IT"],
    "salary": [45000, 35000, 55000, 60000, 40000, 50000, 65000],
    "experience": [4, 2, 6, 8, 3, 5, 9]
}

df = pd.DataFrame(data)
print(df)

#Complete these five tasks:
#1. Display employees with salary greater than ₹45,000.

salary_masked=df['salary']>45000
print(df[salary_masked])

#2. Calculate average salary for each department.
avg_salary=df.groupby('department')['salary'].mean()
print(avg_salary)

#3. Find the department with the highest average salary.
max_salary=df.groupby('department')['salary'].mean()
max_department=max_salary.idxmax()
print(max_department)

#4. Create a new column salary_after_increment with a 15% increment.
df['salary_after_increment']=df['salary']*0.15+df['salary']
print(df)

#5. Display employees with at least 5 years of experience, sorted by salary in descending order.
greater=df['experience']>=5
print(df[greater].sort_values(by='salary',ascending=False))

