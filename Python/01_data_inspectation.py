import pandas as pd
from pathlib import Path

project_root=Path(__file__).resolve().parent.parent

file_path=project_root/"Dataset"/"Raw"/"uber_raw_data.xlsx"

df=pd.read_excel(file_path)

# Display top 5 rows

print(df.head())

# Display dataset dimension

print("Dataset Shape",df.shape)

# Display dataset information

print(df.info())

# Display dataset description

print(df.describe())

# Display dataset columns

print(df.columns)

# Display dataset null values

print(df.isnull().sum())

# Display dataset unique values

print(df.nunique())

# check datatype

print(df.dtypes)


