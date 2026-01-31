def profile_data(df):
    profile = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": df.isnull().sum(),
        "duplicates": df.duplicated().sum(),
        "data_types": df.dtypes
    }
    return profile
