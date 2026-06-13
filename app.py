import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Forecast Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Sales Forecasting Dashboard")

st.markdown("---")

forecast_df = pd.read_csv("models/forecast.csv")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Forecast Months",
        "12"
    )

with col2:
    st.metric(
        "Model",
        "ARIMA"
    )

with col3:
    st.metric(
        "Average Forecast",
        f"${forecast_df['Forecasted Sales'].mean():,.0f}"
    )

st.markdown("---")

st.subheader("Forecast Data")

st.dataframe(
    forecast_df,
    use_container_width=True
)

st.markdown("---")

fig = px.line(
    forecast_df,
    x="Date",
    y="Forecasted Sales",
    title="Next 12 Months Sales Forecast"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.download_button(
    "📥 Download Forecast CSV",
    forecast_df.to_csv(index=False),
    "forecast.csv",
    "text/csv"
)

st.markdown("---")

st.success(
    "Sales Forecast generated successfully using ARIMA."
)