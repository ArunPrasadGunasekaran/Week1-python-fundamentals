import pandas as pd

employees = pd.DataFrame({
    "emp_id": [101, 102, 103, 104],
    "employee": ["Arun", "Rahul", "Priya", "Kumar"],
    "dept_id": [1, 2, 1, 3]
})

departments = pd.DataFrame({
    "dept_id": [1, 2, 3],
    "department": ["IT", "HR", "Finance"]
})


df_combine=pd.merge(employees,departments,on='dept_id')
print(df_combine)
print(df_combine[['employee','department']])

jan_sales = pd.DataFrame({
    "employee": ["Arun", "Rahul"],
    "sales": [50000, 60000]
})

feb_sales = pd.DataFrame({
    "employee": ["Priya", "Kumar"],
    "sales": [70000, 45000]
})

#print(jan_sales)
#print(feb_sales)
Vertical_df=pd.concat([jan_sales,feb_sales],axis=0,ignore_index=True)
print(Vertical_df)
Horizontal_df=pd.concat([jan_sales,feb_sales],axis=1)
print(Horizontal_df)


df = pd.DataFrame({
    "employee": ["Arun", "Rahul", "Priya", "Kumar", "Divya"],
    "department": ["IT", "HR", "IT", "Finance", "HR"],
    "salary": [45000, 35000, 55000, 60000, 40000],
    "experience": [4, 2, 6, 8, 3]
})
department_map={'IT':'Information Technology','HR':'Human Resource','Finance':'Finance'}

print("Map")
df['department']=df['department'].map(department_map)
print(df)


print("Apply")
df['salary']=df['salary']+df['salary'].apply(lambda x:x*0.10)
print(df)


print("Vector")
df['salary']=df['salary']+df['salary']*0.10
print(df)