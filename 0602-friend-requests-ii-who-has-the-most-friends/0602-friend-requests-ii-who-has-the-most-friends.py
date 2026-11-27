import pandas as pd

def most_friends(request_accepted: pd.DataFrame) -> pd.DataFrame:
    amigos_requeridos = request_accepted.groupby('requester_id')['accepter_id'].count().reset_index(name='quant_requeridos')
    amigos_aceitos = request_accepted.groupby('accepter_id')['requester_id'].count().reset_index(name='quant_aceitos')
    df1 = amigos_requeridos.rename(columns={'requester_id': 'id', 'quant_requeridos': 'quant'})
    df2 = amigos_aceitos.rename(columns={'accepter_id': 'id', 'quant_aceitos': 'quant'})
    todos_usuarios = pd.concat([df1,df2])
    resultado = todos_usuarios.groupby('id')['quant'].sum().reset_index(name='num')
    return resultado.sort_values(by='num', ascending=False).head(1)

    