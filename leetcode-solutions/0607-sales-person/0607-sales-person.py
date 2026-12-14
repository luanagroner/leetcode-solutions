import pandas as pd

def sales_person(sales_person: pd.DataFrame, company: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    IdentificacaoComp=company.loc[company['name']=="RED",['com_id']]
    IdentificacaoVendedor=orders.loc[orders['com_id'].isin(IdentificacaoComp["com_id"]), ["sales_id"]]
    IdentificacaoNome=sales_person.loc[~sales_person["sales_id"].isin(IdentificacaoVendedor["sales_id"]),["name"]]
    return IdentificacaoNome
    
    