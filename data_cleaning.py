import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

def clean_data(df):
    report = []

    # Remove duplicates
    dup_count = df.duplicated().sum()
    df = df.drop_duplicates()
    report.append(f"Removed {dup_count} duplicate rows")

    # Handle missing values
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            df[col].fillna(df[col].median(), inplace=True)
        else:
            df[col].fillna(df[col].mode()[0], inplace=True)

    report.append("Handled missing values")

    # Outlier removal
    num_cols = df.select_dtypes(include=['int64','float64']).columns
    if len(num_cols) > 0:
        model = IsolationForest(contamination=0.05, random_state=42)
        outliers = model.fit_predict(df[num_cols])
        df = df[outliers == 1]
        report.append("Removed outliers using Isolation Forest")

    return df, report
