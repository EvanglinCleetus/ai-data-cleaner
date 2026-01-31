def analyze_data(df):
    analysis = {}

    # Only numeric columns
    numeric_df = df.select_dtypes(include=['int64', 'float64'])

    if not numeric_df.empty:
        analysis["summary"] = numeric_df.describe()
        analysis["correlation"] = numeric_df.corr()
    else:
        analysis["summary"] = "No numeric data available"
        analysis["correlation"] = None

    return analysis
