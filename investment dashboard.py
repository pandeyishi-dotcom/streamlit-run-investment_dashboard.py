import streamlit as st
import pandas as pd
# Title
st.set_page_config(page_title="Investment Asset Class Dashboard", layout="wide")
st.title("💼 Investment Asset Class Dashboard")

# Data — same as your image
data = {
    "Risk Level": [
        "Moderate", "Low", "Very Low", "Very Low",
        "Moderate", "Low–Moderate", "Moderate", "Very Low"
    ],
    "PERCENTAGE": [
        "10–12%", "7–8%", "6.5–7.5%", "7–8%",
        "8–10%", "6–8%", "8–10%", "4–5%"
    ],
    "Investment PERIOD": [
        "7–10 years", "3–7 years", "5–10 years", "5–10 years",
        "7–15 years", "5–10 years", "7–10 years", "0–2 years"
    ],
    "Key Note": [
        "Participates in India’s long-term growth",
        "Regular income with limited volatility",
        "Sovereign-backed safety",
        "Guaranteed interest income",
        "Inflation-hedged tangible asset",
        "Safe-haven hedge against market turmoil",
        "Global diversification",
        "Maintains liquidity for emergencies"
    ],
    "Logic for Selection": [
        "Blue-chip equity exposure for moderate capital appreciation without extreme volatility",
        "Balances out equity risk and provides tax-efficient fixed income",
        "Ideal for capital protection and predictable returns",
        "Provides liquidity and assured safety — perfect for retirees",
        "Generates passive income and acts as diversification away from markets",
        "Protects portfolio value during inflation or geopolitical stress",
        "Reduces dependence on Indian market cycles and currency risk",
        "Ensures flexibility and avoids forced liquidation of long-term assets"
    ]
}
df = pd.DataFrame(data)
# Sidebar filters
st.sidebar.header("Filter Investments")
risk_filter = st.sidebar.multiselect("Select Risk Level:", options=df["Risk Level"].unique(), default=df["Risk Level"].unique())
period_filter = st.sidebar.multiselect("Select Investment Period:", options=df["Investment PERIOD"].unique(), default=df["Investment PERIOD"].unique())
filtered_df = df[(df["Risk Level"].isin(risk_filter)) & (df["Investment PERIOD"].isin(period_filter))]
# Display table
st.subheader("📊 Filtered Investment Options")
st.dataframe(filtered_df, use_container_width=True)
# Show details of a selected row
st.markdown("---")
st.subheader("🔍 Investment Insight")
selected_index = st.selectbox("Select a row to view more details:", range(len(filtered_df)), format_func=lambda i: f"{filtered_df.iloc[i]['Risk Level']} | {filtered_df.iloc[i]['Key Note']}")
st.write("**Risk Level:**", filtered_df.iloc[selected_index]["Risk Level"])
st.write("**Expected Return:**", filtered_df.iloc[selected_index]["PERCENTAGE"])
st.write("**Investment Period:**", filtered_df.iloc[selected_index]["Investment PERIOD"])
st.write("**Key Note:**", filtered_df.iloc[selected_index]["Key Note"])
st.write("**Logic for Selection:**", filtered_df.iloc[selected_index]["Logic for Selection"])
st.markdown("---")
st.caption("Developed by Ishu | Investment Asset Class Visualizer")

