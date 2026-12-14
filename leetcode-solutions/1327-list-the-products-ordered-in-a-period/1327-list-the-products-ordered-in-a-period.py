import pandas as pd

def list_products(products: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    unido = pd.merge(orders,products, on= "product_id", how="inner")
    unido_filtrado = unido[(unido["order_date"] >= "2020-02-01") & (unido["order_date"] < "2020-03-01")]
    agrupado = unido_filtrado.groupby('product_name', as_index=False)['unit'].sum()
    agrupado_filtrado = agrupado[(agrupado["unit"]>= 100)]
    return agrupado_filtrado