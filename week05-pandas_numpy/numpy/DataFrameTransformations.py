import pandas as pd
import numpy as np


data = {
    "employee": ["Arun", "Rahul", "Priya", "Kumar", "Divya"],
    "department": ["IT", "HR", "IT", "Finance", "HR"],
    "salary": [45000, 35000, 55000, 60000, 40000],
    "experience": [4, 2, 6, 8, 3]
}
df = pd.DataFrame(data)
print(df)
df['annual_salary']=df['salary']*12
print(df)
df['bonus']=(df['annual_salary']*(10/100))
print(df)
df['seniority']=np.where(df['experience']>=5,'Senior','Junior')
print(df)
df['salary']=df['salary']+5000
print(df)
df = df.drop(columns='bonus')
print(df)
df = df.rename(columns={'employee': 'employee_name'})
print(df)

#GroupBy
print('Calculate the average salary for each department.')
avg_salary=df.groupby('department')['salary'].mean()
print(avg_salary)
print('Calculate the total salary for each department.')
total_salary=df.groupby('department')['salary'].sum()
print(total_salary)
print('Count the number of employees in each department.')
count_salary=df.groupby('department')['salary'].count()
print(count_salary)
print('Find the maximum salary in each department.')
max_salary=df.groupby('department')['salary'].max()
print(max_salary)
print('Calculate both average salary and maximum experience for each department.')
max_salary=df.groupby('department',as_index=False).agg(Avg_salary=('salary','mean'),Max_experience=('experience','max'))
print(max_salary)



