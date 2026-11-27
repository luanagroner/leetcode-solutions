import pandas as pd

def find_investments(insurance: pd.DataFrame) -> pd.DataFrame:
    tiv_2015_igual = insurance[insurance.duplicated(subset=['tiv_2015'], keep=False)].copy() 
    lat_lon_unicos = insurance[~insurance.duplicated(subset=['lat','lon'], keep=False)].copy() 
    resultado = pd.merge(tiv_2015_igual,lat_lon_unicos[['pid']], on='pid',how='inner')
    soma=round(resultado['tiv_2016'].sum(), 2)
    return pd.DataFrame({'tiv_2016': [soma]})
