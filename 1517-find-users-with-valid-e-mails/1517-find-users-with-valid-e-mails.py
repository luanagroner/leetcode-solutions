import pandas as pd
def valid_emails(users: pd.DataFrame) -> pd.DataFrame:
    filtro = r"^[a-zA-Z][a-zA-Z0-9._-]*@leetcode\.com$"
    return users[users['mail'].astype(str).str.contains(filtro, regex=True, na=False)]

