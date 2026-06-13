from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.arima.model import ARIMA
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    r"C:\Users\G kiran kumar\Downloads\Sample - Superstore.csv\Sample - Superstore.csv",
    encoding="latin1"
)

df['Order Date'] = pd.to_datetime(df['Order Date'])

monthly_sales = df.groupby(
    df['Order Date'].dt.to_period('M')
)['Sales'].sum()

monthly_sales = monthly_sales.to_frame()

monthly_sales.index = monthly_sales.index.to_timestamp()

model = ARIMA(monthly_sales['Sales'], order=(5,1,0))

model_fit = model.fit()

forecast = model_fit.forecast(steps=12)

print("\nNext 12 Months Forecast:")
print(forecast)

model = ARIMA(monthly_sales['Sales'], order=(5,1,0))

model_fit = model.fit()

forecast = model_fit.forecast(steps=12)

plt.figure(figsize=(12,6))

plt.plot(
    monthly_sales.index,
    monthly_sales['Sales'],
    label="Actual Sales"
)

plt.plot(
    forecast.index,
    forecast,
    label="Forecasted Sales"
)

plt.title("Sales Forecast for Next 12 Months")
plt.xlabel("Date")
plt.ylabel("Sales")

plt.legend()

plt.grid(True)

plt.savefig("images/sales_forecast.png")

plt.show()

forecast_df = pd.DataFrame({
    "Date": forecast.index,
    "Forecasted Sales": forecast.values
})

forecast_df.to_csv(
    "models/forecast.csv",
    index=False
)

print("Forecast CSV saved successfully!")

forecast_df = pd.DataFrame({
    "Date": forecast.index,
    "Forecasted Sales": forecast.values
})

forecast_df.to_csv(
    "models/forecast.csv",
    index=False
)

print("Forecast CSV Saved!")