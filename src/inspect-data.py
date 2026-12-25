import pandas as pd

houses = pd.read_csv("data/houses.csv")

print(houses.isnull().sum())