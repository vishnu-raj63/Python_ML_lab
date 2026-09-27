import pandas as pd
from sklearn.datasets import load_wine

wine = load_wine()

df = pd.DataFrame(wine.data, columns=wine.feature_names)
df["target"] = wine.target

print("First Five Rows")
print(df.head())

print("\nShape")
print(df.shape)

print("\nInformation")
df.info()

print("\nStatistical Summary")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

print("\nCorrelation Matrix")
print(df.corr(numeric_only=True))