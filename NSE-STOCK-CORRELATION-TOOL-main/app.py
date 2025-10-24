import yfinance as yf
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

# Set Streamlit page configuration
st.set_page_config(page_title="NSE Stock Correlation Tool", layout="wide")

# Fetch historical stock data
def fetch_data(tickers, start_date, end_date):
    data = yf.download(tickers, start=start_date, end=end_date)
    return data['Adj Close']

# Calculate returns
def calculate_returns(data):
    returns = data.pct_change().dropna()
    return returns

# Calculate correlation matrix
def calculate_correlation(returns):
    correlation_matrix = returns.corr()
    return correlation_matrix

# Plot correlation matrix
def plot_correlation_matrix(correlation_matrix):
    plt.figure(figsize=(12, 10))
    sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap='coolwarm', square=True)
    plt.title('Stock Correlation Matrix')
    st.pyplot(plt)  # Display the plot in Streamlit

# Find highly correlated pairs
def find_highly_correlated_pairs(correlation_matrix, threshold=0.8):
    correlated_pairs = []
    for stock in correlation_matrix.columns:
        for other_stock in correlation_matrix.columns:
            if stock != other_stock and correlation_matrix[stock][other_stock] >= threshold:
                correlated_pairs.append((stock, other_stock, correlation_matrix[stock][other_stock]))
    return correlated_pairs

# Streamlit app layout
st.title("NSE Stock Correlation Matrix Tool")
st.write("Analyze stock correlations and identify highly correlated pairs for better hedging decisions.")

# User inputs
tickers_input = st.text_input("Enter stock tickers (comma-separated):", "RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, SBIN.NS")
start_date = st.date_input("Start Date", pd.to_datetime("2023-01-01"))
end_date = st.date_input("End Date", pd.to_datetime("2024-01-01"))
correlation_threshold = st.slider("Correlation Threshold", 0.0, 1.0, 0.8)

# Process user inputs
tickers = [ticker.strip() for ticker in tickers_input.split(",")]

# Fetch and process data when "Analyze" button is clicked
if st.button("Analyze"):
    # Fetch stock data
    stock_data = fetch_data(tickers, start_date, end_date)
    
    # Calculate returns
    stock_returns = calculate_returns(stock_data)
    
    # Calculate correlation matrix
    correlation_matrix = calculate_correlation(stock_returns)
    
    # Display the correlation matrix
    st.subheader("Correlation Matrix")
    st.write(correlation_matrix)
    
    # Plot the correlation matrix heatmap
    st.subheader("Correlation Matrix Heatmap")
    plot_correlation_matrix(correlation_matrix)
    
    # Display highly correlated pairs
    st.subheader("Highly Correlated Stock Pairs")
    highly_correlated_pairs = find_highly_correlated_pairs(correlation_matrix, threshold=correlation_threshold)
    for pair in highly_correlated_pairs:
        st.write(f"{pair[0]} and {pair[1]} with correlation: {pair[2]:.2f}")
