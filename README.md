# Stationary-vs.-Non-Stationary-Series-Differencing
Python workflow using Jugaad Data to fetch NSE stock prices, run ADF tests for stationarity, compute differences and log returns, and visualize non-stationary prices vs stationary returns for Infosys. Includes ADF interpretation and plots.
This project performs a complete time-series stationarity analysis on Infosys (INFY) using official NSE data fetched through Jugaad Data. It demonstrates how financial time series behave, how to test for stationarity, and how to transform price data into stable return series suitable for modeling.

📌 Features

Fetch historical NSE data using Jugaad Data

Clean and extract price series

Perform Augmented Dickey–Fuller (ADF) tests

Test raw prices, differenced prices, and log returns

Identify stationarity vs non-stationarity

Generate visual plots with Matplotlib

Prepare data for ARIMA, forecasting, or quantitative models

📊 Concepts Demonstrated
1. Non-Stationarity of Stock Prices

Stock prices typically follow a random walk.
The ADF test on raw prices confirms:

High p-value

Fail to reject null hypothesis
➡ Prices are non-stationary.

2. Differencing to Remove Trend

First differences (ΔPₜ = Pₜ − Pₜ₋₁) remove the trend.
The ADF test on differenced data usually shows:

Low p-value

Reject null hypothesis
➡ Differenced prices become stationary.

3. Log Returns

Log returns are defined as:

Rₜ = log(Pₜ) − log(Pₜ₋₁)


Financial log returns are generally more stable and model-friendly.
The ADF test shows:

Stationary

Suitable for statistical modeling, volatility estimation, ARMA/ARIMA, etc.

📈 Visualizations Included

You will see:

Infosys Closing Prices (trending, non-stationary)

Infosys Log Returns (stable, stationary)

These plots clearly show how differencing stabilizes the series.

🛠️ Tech Stack

Python

Jugaad Data (NSE data API)

NumPy / Pandas

Statsmodels (ADF test)

Matplotlib

🚀 Use Cases

Useful for:

Quantitative finance research

Time-series forecasting models

Volatility modeling

Algorithmic trading system prep

Stationarity analysis education

📁 Code Included

Data download

ADF test function

Differencing

Log return computation

Plotting scripts
