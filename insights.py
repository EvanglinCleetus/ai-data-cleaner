def generate_insights(df):
    insights = []

    # Check missing values
    if df.isnull().sum().sum() == 0:
        insights.append("No missing values present after cleaning.")

    # Work ONLY on numeric columns
    numeric_df = df.select_dtypes(include=['int64', 'float64'])

    if numeric_df.shape[1] > 1:
        corr = numeric_df.corr().abs()
        high_corr = [
            (i, j) for i in corr.columns for j in corr.columns
            if i != j and corr.loc[i, j] > 0.8
        ]

        if high_corr:
            insights.append("Strong correlation detected between numeric features.")
    else:
        insights.append("Not enough numeric data for correlation insights.")

    return insights
