
import pandas as pd
data = {
    "employee": ["Arun", "Rahul", "Priya", "Kumar", "Divya"],
    "department": ["IT", "HR", None, "Finance", "HR"],
    "salary": [45000, None, 55000, 60000, None],
    "experience": [4, 2, None, 8, 3]
}

df = pd.DataFrame(data)
print(df)


#Write code to:
print("Identify missing values in each column.")
print(df.isnull())
print("Count missing values in each column.")
print(df.isnull().sum())
print("Display rows containing at least one missing value.")
missing_rows = df[df.isna().any(axis=1)]
print(missing_rows)
print("Remove rows containing missing values.")
df_remove=df.dropna()
print(df_remove)
print("Replace missing salary values with the average salary.")
salary=df['salary'].mean()
df["salary"]=df["salary"].fillna(salary)
print(df)
print("Replace missing department values with Unknown")
df['department']=df['department'].fillna('UnKnown')
print(df)
print("Create a new column annual_salary by multiplying monthly salary by 12.")

print("Create a column bonus equal to 10% of annual salary.")

#printCreate a column seniority:
#   - Experience >= 5 → "Senior"
#   - Otherwise → "Junior"
#4. Increase everyone's monthly salary by ₹5,000.
#5. Delete the bonus column.
#6. Rename employee to employee_name.