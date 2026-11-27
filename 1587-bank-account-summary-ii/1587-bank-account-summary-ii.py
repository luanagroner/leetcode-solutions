import pandas as pd

def account_summary(users: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame:
    
    agrupado = transactions.groupby('account', as_index=False)['amount'].sum()
    agrupado = agrupado[agrupado['amount'] > 10000]
    resultado = users.merge(agrupado, on='account')
    return resultado.rename(columns={'amount': 'balance'})[['name', 'balance']]
