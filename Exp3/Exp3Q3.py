import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, MinMaxScaler

data = {
    "Age": [20, 21, None, 23, 24],
    "Salary": [25000, 30000, 28000, None, 40000]
}

df = pd.DataFrame(data)

imputer = SimpleImputer(strategy="median")

filled_data = imputer.fit_transform(df)

standard_scaler = StandardScaler()
standard_data = standard_scaler.fit_transform(filled_data)

minmax_scaler = MinMaxScaler()
minmax_data = minmax_scaler.fit_transform(filled_data)

standard_df = pd.DataFrame(
    standard_data,
    columns=df.columns
)

minmax_df = pd.DataFrame(
    minmax_data,
    columns=df.columns
)

print("Original Data")
print(df)

print("\nData After Missing Value Treatment")
print(pd.DataFrame(filled_data, columns=df.columns))

print("\nStandardScaler")
print(standard_df)

print("\nMinMaxScaler")
print(minmax_df)