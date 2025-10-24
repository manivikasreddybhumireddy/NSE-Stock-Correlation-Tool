# NSE-STOCK-CORRELATION-TOOL
The stock correlation tool built with Streamlit allows users to analyze the correlations between stocks listed on the NSE (National Stock Exchange) over a selected time period. The purpose of this tool is to help investors and analysts identify highly correlated stock pairs, which can inform hedging strategies and diversification decisions. Here’s a breakdown of how the tool works and what each component does:

# 1. User Interface and Inputs
When you open the tool in your browser (e.g., by visiting http://localhost:8501 after running the app), you’ll see a simple interface where you can provide inputs for analysis.

Enter Stock Tickers: In this input box, users can specify which NSE-listed stocks to analyze. Tickers should be separated by commas and should follow the Yahoo Finance format for NSE stocks (e.g., RELIANCE.NS for Reliance Industries, TCS.NS for Tata Consultancy Services).

Date Range Selection: Users select the start and end dates for the time period they want to analyze. This will determine how much historical price data is pulled for each stock. For example, you might want data from the last year or the last five years to see recent correlations.

Correlation Threshold Slider: This slider lets users set a threshold for "highly correlated" pairs. For example, setting the threshold at 0.8 will filter and display only stock pairs with a correlation coefficient of 0.8 or higher. Adjusting the threshold helps in focusing on more strongly correlated pairs, which are often more relevant for hedging or diversification.

# 2. Data Processing Workflow
When you click Analyze, the tool performs several steps in the background to gather and process the data.

Fetch Historical Stock Data: Using yfinance, the tool retrieves daily adjusted closing prices for each stock over the selected date range. Adjusted closing prices account for dividends and stock splits, providing a more accurate picture of price changes.

Calculate Daily Returns: Once prices are gathered, the tool calculates the daily returns for each stock. This is done by taking the percentage change of closing prices from one day to the next. Returns, rather than raw prices, are used to ensure the correlation calculation reflects changes in stock values relative to their prior performance.

Calculate Correlation Matrix: The tool computes a correlation matrix for the selected stocks based on their daily returns. A correlation matrix is a table that shows the correlation coefficient (a value between -1 and 1) for each pair of stocks.

Positive Correlation: Values close to +1 indicate that stocks tend to move in the same direction.
Negative Correlation: Values close to -1 indicate that stocks move in opposite directions.
Zero Correlation: Values near 0 indicate no strong relationship between the stock movements.
# 3. Results and Visualization
After processing the data, the tool displays the results in three main sections.

Correlation Matrix Table: This table provides a numerical view of the correlation matrix. Each cell shows the correlation coefficient between two stocks. For example, if RELIANCE.NS and TCS.NS have a correlation of 0.85, it means their prices move together quite closely.

Correlation Matrix Heatmap: The heatmap visualizes the correlation matrix with colors, where the intensity represents the strength of the correlation. Warmer colors (e.g., red) typically indicate strong positive correlations, while cooler colors (e.g., blue) indicate weaker or negative correlations. This makes it easy to visually identify clusters of stocks that are closely related.

Highly Correlated Stock Pairs: Based on the correlation threshold set by the user, the tool identifies and lists pairs of stocks with correlations above that threshold. For example, if the threshold is set to 0.8, only pairs with a correlation coefficient of 0.8 or higher will be shown. This list is helpful for users who want to focus on the strongest relationships.

# 4. Application and Use Cases
This tool has several practical applications for financial analysis:

Hedging Decisions: Highly correlated stocks tend to move in similar directions. This tool can help identify these pairs, which is useful in hedging strategies. For example, an investor might want to hedge a position in one stock with another highly correlated stock to protect against market movements.

Diversification: Diversification aims to reduce risk by spreading investments across uncorrelated assets. This tool helps identify stocks with low or negative correlations, which can be used to build a more balanced portfolio.

Market Insights: Understanding correlations between stocks can provide insights into market dynamics. For instance, highly correlated stocks might belong to the same sector, react similarly to economic events, or have similar business cycles.

Here are some popular NSE stock tickers that you can use with the tool. Remember, on Yahoo Finance, NSE tickers typically end with .NS to specify they are from the National Stock Exchange of India.

# Common NSE Stock Tickers
Reliance Industries: RELIANCE.NS
Tata Consultancy Services (TCS): TCS.NS
Infosys: INFY.NS
HDFC Bank: HDFCBANK.NS
State Bank of India (SBI): SBIN.NS
ICICI Bank: ICICIBANK.NS
Bharti Airtel: BHARTIARTL.NS
Hindustan Unilever: HINDUNILVR.NS
Kotak Mahindra Bank: KOTAKBANK.NS
Asian Paints: ASIANPAINT.NS
Bajaj Finance: BAJFINANCE.NS
Axis Bank: AXISBANK.NS
ITC Ltd: ITC.NS
Maruti Suzuki: MARUTI.NS
Larsen & Toubro (L&T): LT.NS
Tata Motors: TATAMOTORS.NS
Wipro: WIPRO.NS
HCL Technologies: HCLTECH.NS
Sun Pharmaceutical: SUNPHARMA.NS
Dr. Reddy's Laboratories: DRREDDY.NS
Ultratech Cement: ULTRACEMCO.NS
Nestle India: NESTLEIND.NS
Power Grid Corporation: POWERGRID.NS
NTPC Ltd: NTPC.NS
Adani Ports: ADANIPORTS.NS
Usage Tips
When entering multiple tickers in the tool, separate them with commas (e.g., RELIANCE.NS, TCS.NS, INFY.NS). You can select other stocks as well, as long as they are listed on the NSE with .NS at the end of their ticker symbol on Yahoo Finance.

# Summary of Tool Workflow
User inputs tickers, date range, and correlation threshold.
Tool fetches historical price data for the selected tickers using yfinance.
Calculates daily returns and correlation matrix.
Displays the correlation matrix as a table and heatmap.
Lists highly correlated stock pairs based on the user-defined threshold.
This straightforward workflow makes the tool easy to use and provides clear, actionable insights into the relationships between NSE-listed stocks.
