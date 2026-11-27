import pandas as pd
from decimal import Decimal, ROUND_HALF_UP

def queries_stats(queries: pd.DataFrame) -> pd.DataFrame:
    
    queries['quality'] = queries['rating'] / queries['position']
    resultado_1 = queries.groupby('query_name')[['quality']].mean().apply(round_up_2).reset_index()

    queries['menor_3'] = queries["rating"] < 3
    menor_que_3 = queries.groupby('query_name')['menor_3'].sum()
    total = queries.groupby('query_name')["rating"].count()
    total = (menor_que_3 / total)*100
    total = round_up_2(total).reset_index(name='poor_query_percentage')

    return pd.merge(resultado_1, total, on='query_name')

def round_up_2(series):
    series = series.apply(lambda x: x*100)
    series = series.apply(lambda x: np.ceil(x) if str(x).split('.')[1].startswith('5') else x)
    return (series/100).round(2)
