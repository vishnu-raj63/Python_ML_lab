import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

data = {
    "Age": [21, 22, None, 24, 25],
    "Salary": [25000, 30000, 28000, None, 42000],
    "Department": ["IT", "HR", "IT", "Sales", None],
    "Years of Experience": [1, 2, 1, 3, None]
}

df = pd.DataFrame(data)

numeric_features = ["Age", "Salary", "Years of Experience"]
categorical_features = ["Department"]

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_features),
    ("cat", categorical_pipeline, categorical_features)
])

processed_data = preprocessor.fit_transform(df)

columns = (
    numeric_features +
    list(preprocessor.named_transformers_["cat"]
         .named_steps["encoder"]
         .get_feature_names_out(categorical_features))
)

processed_df = pd.DataFrame(processed_data, columns=columns)

print("Original Data")
print(df)

print("\nProcessed Data")
print(processed_df)