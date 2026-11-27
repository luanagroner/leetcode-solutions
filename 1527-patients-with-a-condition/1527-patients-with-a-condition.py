import pandas as pd

def find_patients(patients: pd.DataFrame) -> pd.DataFrame:
    filtro=patients['conditions'].str.contains('^DIAB1| DIAB1',case=False,regex=True) 
    return patients[filtro]