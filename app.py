import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="🦠 COVID-19 Tracker - India",
    page_icon="🧬",
    layout="wide"
)

df = pd.read_csv("data/covid_data.csv")

df.rename(columns={
    'Total Confirmed cases': 'Confirmed',
    'Death': 'Deaths',
    'Cured/Discharged/Migrated': 'Recovered'
}, inplace=True)

df['Date'] = pd.to_datetime(df['Date'])
df[['Confirmed', 'Recovered', 'Deaths']] = df[['Confirmed', 'Recovered', 'Deaths']].apply(pd.to_numeric, errors='coerce')
daily_totals = df.groupby('Date')[['Confirmed', 'Recovered', 'Deaths']].sum().reset_index()

latest = daily_totals.iloc[-1]
previous = daily_totals.iloc[-2]

confirmed_today = latest['Confirmed'] - previous['Confirmed']
recovered_today = latest['Recovered'] - previous['Recovered']
deaths_today = latest['Deaths'] - previous['Deaths']

st.markdown("<h1 style='text-align: center; color: #2c3e50;'>🦠 COVID-19 India Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Visual analysis of confirmed, recovered, and death cases over time</p>", unsafe_allow_html=True)
st.markdown("---")

col1, col2, col3 = st.columns(3)

col1.metric("✅ Total Confirmed", f"{int(latest['Confirmed']):,}", f"+{int(confirmed_today):,}")
col2.metric("💚 Total Recovered", f"{int(latest['Recovered']):,}", f"+{int(recovered_today):,}")
col3.metric("🕯️ Total Deaths", f"{int(latest['Deaths']):,}", f"+{int(deaths_today):,}")

st.markdown("---")

st.subheader("📊 Trends Over Time")

options = st.multiselect("Select trends to show:", ['Confirmed', 'Recovered', 'Deaths'], default=['Confirmed', 'Recovered', 'Deaths'])

fig, ax = plt.subplots(figsize=(12, 5))

if 'Confirmed' in options:
    ax.plot(daily_totals['Date'], daily_totals['Confirmed'], label='Confirmed', color='royalblue')
if 'Recovered' in options:
    ax.plot(daily_totals['Date'], daily_totals['Recovered'], label='Recovered', color='orange')
if 'Deaths' in options:
    ax.plot(daily_totals['Date'], daily_totals['Deaths'], label='Deaths', color='crimson')

ax.set_title("Daily COVID-19 Trends in India")
ax.set_xlabel("Date")
ax.set_ylabel("Number of Cases")
ax.legend()
plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

with st.expander("🔍 View raw daily totals data"):
    st.dataframe(daily_totals.tail(10), use_container_width=True)

st.markdown("---")
st.markdown(
    "<p style='text-align: center; font-size: 14px;'>Data Source: Kaggle COVID-19 India</p>",
    unsafe_allow_html=True
)
