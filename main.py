# -----------------------------------------
# IMPORTS
# -----------------------------------------
from jugaad_data.nse import stock_df
import datetime as dt
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller

# -----------------------------------------
# 1. DOWNLOAD INDIAN STOCK DATA (INFOSYS)
# -----------------------------------------
# Using JugaadData which fetches official NSE historical data
start = dt.date(2015, 1, 1)
end   = dt.date(2025, 1, 1)

df = stock_df("INFY", from_date=start, to_date=end)

# NSE data column names (uppercase): OPEN, HIGH, LOW, CLOSE, VOLUME, DATE
prices = df["CLOSE"].dropna()

# -----------------------------------------
# 2. ADF TEST FUNCTION (CHECK STATIONARITY)
# -----------------------------------------
def adf_test(series, title=""):
    print(f"\n====== ADF TEST: {title} ======")
    result = adfuller(series, autolag='AIC')
    labels = ['ADF Statistic', 'p-value', '# Lags Used', '# Observations']
    out = pd.Series(result[0:4], index=labels)
    print(out)
    if result[1] <= 0.05:
        print("=> Stationary (reject H0 of unit root)")
    else:
        print("=> Non-stationary (fail to reject H0)")

# -----------------------------------------
# 3. RUN ADF TEST ON PRICE SERIES
# -----------------------------------------
# Prices usually follow a random walk → non-stationary
adf_test(prices, "INFOSYS Closing Prices")

# -----------------------------------------
# 4. FIRST DIFFERENCE (ΔP_t = P_t - P_{t-1})
# -----------------------------------------
diff_prices = prices.diff().dropna()
adf_test(diff_prices, "Differenced Prices (ΔP_t)")

# -----------------------------------------
# 5. LOG RETURNS (R_t = log(P_t) - log(P_{t-1}))
# -----------------------------------------
log_returns = np.log(prices).diff().dropna()
adf_test(log_returns, "Log Returns (Stationary)")

# -----------------------------------------
# 6. PLOTTING RESULTS
# -----------------------------------------
plt.figure(figsize=(12,5))
plt.plot(prices, label="INFY Closing Prices")
plt.title("Infosys Stock Price (Non-Stationary)")
plt.xlabel("Date"); plt.ylabel("Price")
plt.legend()
plt.show()

plt.figure(figsize=(12,5))
plt.plot(log_returns, label="INFY Log Returns")
plt.title("Infosys Log Returns (Stationary After Differencing)")
plt.xlabel("Date"); plt.ylabel("Log Return")
plt.legend()
plt.show()
