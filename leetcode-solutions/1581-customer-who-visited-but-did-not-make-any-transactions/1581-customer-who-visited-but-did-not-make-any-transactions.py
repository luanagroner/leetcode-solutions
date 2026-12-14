import pandas as pd

def find_customers(visits: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame:
    
    merge=pd.merge(visits, transactions, on = 'visit_id', how='left')
    agrupado=merge.groupby("customer_id")["transaction_id"].apply(lambda x: x.isna().sum()).reset_index(name="count_no_trans")
    agrupado = agrupado[agrupado["count_no_trans"] > 0]
    return agrupado



    