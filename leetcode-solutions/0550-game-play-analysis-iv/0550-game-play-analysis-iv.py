import pandas as pd

def gameplay_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    activity['primeiro_login'] = activity.groupby('player_id')['event_date'].transform('min') 
    jogadores_seguidos = activity[
        (activity['event_date'] - activity['primeiro_login']).dt.days == 1]['player_id'].nunique()
    total_jogadores=activity['player_id'].nunique()
    resultado=pd.DataFrame({'fraction': [round(jogadores_seguidos / total_jogadores, 2)]})
    return resultado