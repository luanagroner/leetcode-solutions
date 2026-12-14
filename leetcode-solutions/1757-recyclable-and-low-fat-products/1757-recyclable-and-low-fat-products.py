import pandas as pd

def find_products(products: pd.DataFrame) -> pd.DataFrame:
  filtro = (products["low_fats"] == "Y") & (products["recyclable"] == "Y")
  return products[filtro].iloc[:, [0]]  