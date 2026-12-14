import pandas as pd

def find_managers(employee: pd.DataFrame) -> pd.DataFrame:
    gerente_maior_cinco=employee.groupby('managerId')['id'].count().reset_index().loc[lambda x: x['id'] >= 5]
    resultado=pd.merge(employee, gerente_maior_cinco, left_on='id', right_on='managerId', how='inner')
    return resultado[['name']]