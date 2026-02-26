import os
import streamlit as st

st.write("Running from:", os.getcwd())
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
import json

# ---------------- PAGE CONFIG ----------------
tab1, tab2 = st.tabs(["📊 Transaction Dashboard", "📑 Case Study"])

with tab1:
    st.header("PhonePe Transaction Insights Dashboard")
st.set_page_config(page_title="PhonePe Analytics", layout="wide")
st.title("📊 PhonePe India Transaction Overview")

# ---------------- DB CONNECTION ----------------
engine = create_engine("mysql+pymysql://root:root1234@localhost/phonepe_insights")

# ---------------- LOAD GEOJSON ----------------
with open("india_states.geojson") as f:
    india_geojson = json.load(f)

# ---------------- FILTERS ----------------
col1, col2 = st.columns(2)

years = pd.read_sql(
    "SELECT DISTINCT year FROM aggregated_transaction ORDER BY year",
    engine
)

with col1:
    year = st.selectbox("Select Year", years["year"])

states = pd.read_sql(
    "SELECT DISTINCT state FROM aggregated_transaction ORDER BY state",
    engine
)

with col2:
    state = st.selectbox("Select State", ["All"] + states["state"].tolist())

# ---------------- DATA QUERY ----------------
if state == "All":
    query = f"""
    SELECT state, SUM(transaction_amount) as amount
    FROM aggregated_transaction
    WHERE year={year}
    GROUP BY state
    """
else:
    query = f"""
    SELECT state, SUM(transaction_amount) as amount
    FROM aggregated_transaction
    WHERE year={year} AND state='{state}'
    GROUP BY state
    """

df = pd.read_sql(query, engine)

# ---------------- STATE NAME CLEANING ----------------
df["state"] = df["state"].str.replace("-", " ").str.lower()

state_mapping = {
    "andaman & nicobar islands": "Andaman & Nicobar Islands",
    "andhra pradesh": "Andhra Pradesh",
    "arunachal pradesh": "Arunachal Pradesh",
    "assam": "Assam",
    "bihar": "Bihar",
    "chandigarh": "Chandigarh",
    "chhattisgarh": "Chhattisgarh",
    "dadra & nagar haveli & daman & diu": "Dadra and Nagar Haveli and Daman and Diu",
    "delhi": "NCT of Delhi",
    "goa": "Goa",
    "gujarat": "Gujarat",
    "haryana": "Haryana",
    "himachal pradesh": "Himachal Pradesh",
    "jammu & kashmir": "Jammu & Kashmir",
    "jharkhand": "Jharkhand",
    "karnataka": "Karnataka",
    "kerala": "Kerala",
    "ladakh": "Ladakh",
    "madhya pradesh": "Madhya Pradesh",
    "maharashtra": "Maharashtra",
    "manipur": "Manipur",
    "meghalaya": "Meghalaya",
    "mizoram": "Mizoram",
    "nagaland": "Nagaland",
    "odisha": "Odisha",
    "puducherry": "Puducherry",
    "punjab": "Punjab",
    "rajasthan": "Rajasthan",
    "sikkim": "Sikkim",
    "tamil nadu": "Tamil Nadu",
    "telangana": "Telangana",
    "tripura": "Tripura",
    "uttar pradesh": "Uttar Pradesh",
    "uttarakhand": "Uttarakhand",
    "west bengal": "West Bengal"
}

df["state"] = df["state"].map(state_mapping).fillna(df["state"])

# ---------------- MAP ----------------
fig = px.choropleth(
    df,
    geojson=india_geojson,
    featureidkey="properties.ST_NM",
    locations="state",
    color="amount",
    color_continuous_scale="Reds",
    hover_name="state",
    hover_data={"amount": ":,.0f"}
)

fig.update_geos(fitbounds="locations", visible=False)

st.plotly_chart(fig, use_container_width=True)

# ---------------- DATA TABLE ----------------
st.subheader("State-wise Transaction Data")
st.dataframe(df, use_container_width=True)

# ---------------- TAB 2 ----------------
with tab2:
    st.title("📑 PhonePe Data Case Study Report")
    st.caption("Data Driven Insights using PhonePe Pulse Dataset")
    st.divider()
    st.header("📑 PhonePe Case Study")

    st.subheader("Problem Statement")
    st.write("""
    Analyze digital transaction growth across India using PhonePe data.
    The objective is to identify adoption patterns, high performing states,
    and transaction behavior across years and quarters.
    """)

    st.subheader("Dataset Description")
    st.write("""
    The dataset contains:
    - State
    - Year
    - Quarter
    - Transaction Count
    - Transaction Amount
    - Registered Users
    """)

    st.divider()

# ---------------- DATA CONNECTION ----------------
query = "SELECT state, year, quarter, transaction_amount FROM map_transaction LIMIT 20"
df = pd.read_sql(query, engine)

st.subheader("Sample Data")
st.dataframe(df, use_container_width=True)

# ---------------- CASE STUDY ANALYSIS ----------------

st.subheader("Key Insights")

st.markdown("""
• Southern states show highest adoption  
• Transactions increased sharply after 2020 (UPI boom)  
• Tier-2 cities contribute major user growth  
• Digital payments peak during festival quarters
""")

# ---------------- CASE STUDY 1 ----------------
st.subheader("Case Study 1: Yearly Growth of Digital Transactions")

st.markdown(" How has digital payment volume grown over the years in India?")

query1 = """
SELECT year, SUM(transaction_amount) AS total_amount
FROM map_transaction
GROUP BY year
ORDER BY year;
"""
df1 = pd.read_sql(query1, engine)

st.dataframe(df1, use_container_width=True)
st.line_chart(df1.set_index("year"))

st.success("""
Digital transactions show consistent year-on-year growth.
Major increase observed after 2020 indicating UPI adoption surge across India.
""")

st.divider()

# ---------------- CASE STUDY 2 ----------------
st.subheader("Case Study 2: Top Performing States")

st.markdown(" Which states contribute the highest transaction value?")

query2 = """
SELECT state, SUM(transaction_amount) AS total_amount
FROM map_transaction
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10;
"""
df2 = pd.read_sql(query2, engine)

st.dataframe(df2, use_container_width=True)
st.bar_chart(df2.set_index("state"))

st.success("""
Highly urbanized and tech-adaptive states dominate transactions.
Indicates strong digital infrastructure and smartphone penetration.
""")

st.divider()

# ---------------- CASE STUDY 3 ----------------
st.subheader("Case Study 3: Quarter-wise Transaction Pattern")

st.markdown(" Do transactions vary across quarters?")

query3 = """
SELECT quarter, SUM(transaction_amount) AS total_amount
FROM map_transaction
GROUP BY quarter
ORDER BY quarter;
"""
df3 = pd.read_sql(query3, engine)

st.dataframe(df3, use_container_width=True)
st.bar_chart(df3.set_index("quarter"))

st.success("""
Higher usage observed in festival quarters.
Digital payments peak during shopping and celebration seasons.
""")

st.divider()
# ---------------- CASE STUDY 4 ----------------
st.subheader("Case Study 4: Registered User Growth")

st.markdown(" How has user adoption increased over time?")

query4 = """
SELECT year, SUM(registered_users) AS users
FROM map_user
GROUP BY year
ORDER BY year;
"""
df4 = pd.read_sql(query4, engine)

st.dataframe(df4, use_container_width=True)
st.line_chart(df4.set_index("year"))

st.success("""
Registered users increase every year showing growing trust in digital payments.
India is rapidly moving towards a cashless economy.
""")

st.divider()
# ---------------- CASE STUDY 5 ----------------
st.subheader("Case Study 5: Transaction Category Analysis")

st.markdown(" Which transaction category is most used?")

query5 = """
SELECT transaction_type, SUM(transaction_amount) AS total
FROM aggregated_transaction
GROUP BY transaction_type
ORDER BY total DESC;
"""
df5 = pd.read_sql(query5, engine)

st.dataframe(df5, use_container_width=True)
st.bar_chart(df5.set_index("transaction_type"))

st.success("""
Peer-to-peer and merchant payments dominate the ecosystem.
Shows UPI is used both for daily purchases and money transfer.
""")
