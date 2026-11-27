import pandas as pd

def invalid_tweets(tweets: pd.DataFrame) -> pd.DataFrame:
    filtro = tweets['content'].str.len()>15
    return tweets[filtro].iloc[:, [0]]