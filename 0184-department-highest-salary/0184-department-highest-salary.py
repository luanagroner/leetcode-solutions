import pandas as pd

def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    employee=employee.merge(department, left_on='departmentId', right_on='id')
    agrupado=employee.groupby('name_y').max()[['departmentId', 'salary']]
    final=agrupado.merge(employee, left_on=['departmentId', 'salary'], right_on=['departmentId','salary'])
    final=final[['name_y','name_x','salary']]
    return final.rename(columns={"name_y": "Department", "name_x": "Employee","salary":"Salary"})