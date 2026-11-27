import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, N: int) -> pd.DataFrame:
    employee=employee.drop_duplicates(subset=['salary'])
    filtro=employee.sort_values(by='salary', ascending=False)
    if N <= 0 or N > len(filtro):
        return pd.DataFrame({f'getNthHighestSalary({N})': [None]})
    else:
        return filtro.iloc[[N-1]][['salary']].rename(columns={'salary': f'getNthHighestSalary({N})'})