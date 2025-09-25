import pandas as pd
import numpy as np
import re

df = pd.read_csv("employee_data.csv", sep=",")

df = df.drop_duplicates()

df['Age'] = pd.to_numeric(df.get('Age'), errors='coerce') if 'Age' in df.columns else np.nan

if 'Age' in df.columns:
    df.loc[df['Age'] == 0, 'Age'] = np.nan
    df['Age'] = df['Age'].fillna(df['Age'].mean())

if 'Department' in df.columns:
    df['Department'] = df['Department'].astype(str).str.strip().str.title().replace({'Nan': np.nan})

if 'Email' in df.columns:
    def clean_email(e):
        if pd.isna(e): return np.nan
        e = str(e).strip().replace("NaN","")
        return e.lower() if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", e) else np.nan
    df['Email'] = df['Email'].apply(clean_email)

if 'Joining_Date' in df.columns or 'joining_date' in df.columns:
    col = 'Joining_Date' if 'Joining_Date' in df.columns else 'joining_date'
    df[col] = pd.to_datetime(df[col], errors='coerce')
    df[col] = df[col].dt.strftime("%Y-%m-%d")

if 'Salary' in df.columns:
    df['Salary'] = df['Salary'].astype(str).str.replace("[^0-9.]", "", regex=True)
    df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')

if 'Name' in df.columns:
    df['Name'] = df['Name'].astype(str).str.strip().str.title()

df.to_csv("employee_data_cleaned.csv", index=False)
print("Cleaning done. Saved as employee_data_cleaned.csv")
