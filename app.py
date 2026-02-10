import streamlit as st
import pandas as pd
import numpy as np

# Set page configuration
st.set_page_config(page_title="My Streamlit App", layout="wide")

# Header
st.title("🎉 Welcome to My Streamlit Website")
st.subtitle("Build interactive web apps with Python")

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.radio("Select a page:", ["Home", "Data Analysis", "About"])

# Home Page
if page == "Home":
    st.header("Home")
    st.write("This is a simple Streamlit application. Navigate using the sidebar to explore different sections.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Users", value=1200, delta=50)
    with col2:
        st.metric(label="Revenue", value="$12,345", delta="$1,200")
    with col3:
        st.metric(label="Growth", value="25%", delta="5%")

# Data Analysis Page
elif page == "Data Analysis":
    st.header("Data Analysis")
    
    # Create sample data
    df = pd.DataFrame({
        'Month': ['January', 'February', 'March', 'April', 'May', 'June'],
        'Sales': [100, 150, 120, 200, 180, 220],
        'Expenses': [50, 60, 55, 80, 75, 90]
    })
    
    st.subheader("Sample Data")
    st.dataframe(df)
    
    st.subheader("Sales Chart")
    st.line_chart(df.set_index('Month')['Sales'])
    
    st.subheader("Data Statistics")
    st.write(df.describe())

# About Page
elif page == "About":
    st.header("About This App")
    st.write("""
    This is a demonstration Streamlit application showcasing:
    - Page navigation with sidebar
    - Interactive components
    - Data visualization
    - Metrics and KPIs
    
    **To run this app:**
    ```
    streamlit run app.py
    ```
    """)
    
    st.info("In the sidebar, you can navigate between different pages of the app.")
