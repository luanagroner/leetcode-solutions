import pandas as pd

def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    join = customers.merge(orders, left_on="id", right_on="customerId", how='left')
    sem_pedidos=join[join['customerId'].isna()]
    sem_pedidos=sem_pedidos[['name']].rename(columns={'name':'Customers'})
    return sem_pedidos