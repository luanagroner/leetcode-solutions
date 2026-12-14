import pandas as pd

def findHeavyAnimals(animals: pd.DataFrame) -> pd.DataFrame:
    filtro=animals['weight']>100
    animals=animals[filtro].sort_values(by='weight', ascending = False)
    return animals.iloc[:, [0]]