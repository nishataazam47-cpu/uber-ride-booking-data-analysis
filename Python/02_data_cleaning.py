import pandas as pd
from pathlib import Path

project_root=Path(__file__).resolve().parent.parent

file_path=project_root/"Dataset"/"Raw"/"uber_raw_data.xlsx"

df=pd.read_excel(file_path)

print(df.dtypes)

# Fixed datatypes for specific columns

df['Time'] = pd.to_datetime(df['Time'], format='%H:%M:%S')
print(df.dtypes)


output_path=project_root/"Dataset"/"Cleaned"/"uber_Cleaned_data.xlsx"

output_path.parent.mkdir(parents=True,exist_ok=True)

df.to_excel(output_path,index=False)

print("Data Cleaned Successfully and saved")