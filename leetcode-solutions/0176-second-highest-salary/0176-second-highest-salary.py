import pandas as pd

def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
    employee=employee.drop_duplicates(subset=['salary'])
    filtro=employee.sort_values(by='salary', ascending=False)
    if len(filtro) <= 1:
        return pd.DataFrame({'SecondHighestSalary': [None]})
    else:
        return filtro.iloc[[1]][['salary']].rename(columns={'salary':'SecondHighestSalary'}) 

    