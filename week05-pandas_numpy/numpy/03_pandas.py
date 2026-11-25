import pandas as pd

data = {
    "employee": ["Arun", "Rahul", "Priya", "Kumar", "Divya"],
    "department": ["IT", "HR", "IT", "Finance", "HR"],
    "salary": [45000, 35000, 55000, 60000, 40000],
    "experience": [4, 2, 6, 8, 3]
}

df = pd.DataFrame(data)
print(df)

#Complete these six tasks:

print("Display the first three rows.")
print(df.head(3))

print("Display the last two rows.")
print(df.tail(2))

print("Find the number of rows and columns.")
print(df.shape)

print("#4. Display all column names.")
print(df.columns)

print("#5. Display the data type of each column.")
print(df.dtypes)

print("#6. Display the statistical summary.")
print(df.describe())

#Exercise 2 — Column selection
print("Using your existing df, write code to:")
print("1. Display only the salary column.")
print(df['salary'])
print("2.Display employee and department columns together.")
print(df[['employee','department']])
print("3.Display the salary of the employee at index 2.")
print(df.iloc[2,2])
print("4. Display the first three rows, but only the employee and salary columns.")
first_three=df.head(3)
print(first_three[['employee','salary']])

#Next exercise — Filtering rows
#Using the same DataFrame, write code to:
print("#1. Display employees whose salary is greater than ₹40,000.")
salary_tab=df['salary']
masked=(salary_tab>40000)
print(df[masked])
print("#2. Display employees belonging to the IT department.")
IT_tab=df['department']
masked_1=(IT_tab=='IT')
print(df[masked_1])
print("#3. Display employees whose experience is at least 4 years.")
experience_tab=df['experience']
masked_2=(experience_tab>=4)
print(df[masked_2])
print("#4. Display employees in the HR department with a salary greater than ₹35,000.")
#masked_3=(df(df['salary']) & (df['department'])=='HR')

#print(df[masked_3])
#Next exercise — Sorting DataFrames
#Using the same DataFrame:
#1. Display employees sorted by salary in ascending order.
df_asce=df.sort_values(by='salary',ascending=True)
print(df_asce)
#2. Display employees sorted by salary in descending order.
df_desc=df.sort_values(by='salary',ascending=False)
print(df_desc)
#3. Display employees sorted by experience in descending order.
df_exp=df.sort_values(by='experience',ascending=False)
print(df_exp)
#4. Sort employees by department (ascending) and salary (descending) together.
df_both=df.sort_values(by=['department','salary'],ascending=[True,False])
print(df_both)


