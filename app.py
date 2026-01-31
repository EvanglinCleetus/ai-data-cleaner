import streamlit as st
from data_loader import load_data
from data_cleaning import clean_data
from data_profiling import profile_data
from analytics import analyze_data
from insights import generate_insights
from visualizations import plot_missing, plot_correlation

st.set_page_config(page_title="AI Data Cleaner")

st.title("AI-Based Data Cleaner with Analytics Intelligence")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file:
    df = load_data(file)

    st.subheader("Raw Data")
    st.dataframe(df.head())

    st.subheader("Data Profile")
    profile = profile_data(df)
    st.write(profile)

    cleaned_df, report = clean_data(df)

    st.subheader("Cleaning Report")
    for r in report:
        st.write("•", r)

    st.subheader("Cleaned Data")
    st.dataframe(cleaned_df.head())

    st.subheader("Visualizations")
    st.pyplot(plot_missing(cleaned_df))
    st.pyplot(plot_correlation(cleaned_df))

    st.subheader("AI Insights")
    insights = generate_insights(cleaned_df)
    for i in insights:
        st.write("•", i)
