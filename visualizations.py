import matplotlib.pyplot as plt
import seaborn as sns

def plot_missing(df):
    fig, ax = plt.subplots()
    sns.heatmap(df.isnull(), cbar=False, ax=ax)
    return fig

def plot_correlation(df):
    numeric_df = df.select_dtypes(include=['int64', 'float64'])

    fig, ax = plt.subplots()
    if numeric_df.shape[1] > 1:
        sns.heatmap(numeric_df.corr(), cmap="coolwarm", ax=ax)
    else:
        ax.text(0.5, 0.5, "Not enough numeric data for correlation",
                horizontalalignment='center', verticalalignment='center')
        ax.axis('off')

    return fig
