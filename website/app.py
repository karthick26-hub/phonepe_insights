import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

st.set_page_config(page_title="PhonePe Analytics", layout="wide")

st.title("📊 PhonePe Transaction Insights Dashboard")

# DB connection
engine = create_engine("mysql+pymysql://root:root1234@localhost/phonepe_insights")

map_trans = pd.read_sql("SELECT * FROM map_transaction", engine)
map_user  = pd.read_sql("SELECT * FROM map_user", engine)

# Sidebar filter
st.sidebar.header("Filters")

selected_state = st.sidebar.selectbox(
    "Select State",
    ["All"] + sorted(map_trans["state"].unique().tolist())
)

if selected_state != "All":
    map_trans = map_trans[map_trans["state"] == selected_state]
    map_user = map_user[map_user["state"] == selected_state]

st.subheader("📊 Overall Summary")

total_txn = int(map_trans["transaction_count"].sum())
total_amount = float(map_trans["transaction_amount"].sum())
total_users = int(map_user["registered_users"].sum())
avg_value = total_amount / total_txn if total_txn != 0 else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", f"{total_txn:,}")
col2.metric("Total Amount", f"₹ {total_amount:,.0f}")
col3.metric("Registered Users", f"{total_users:,}")
col4.metric("Avg Transaction Value", f"₹ {avg_value:,.2f}")

st.subheader("🏆 Top 10 States by Transaction Amount")

top_states = (
    map_trans.groupby("state")["transaction_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))
top_states.plot(kind="bar", ax=ax)

ax.set_ylabel("Transaction Amount (₹)")
ax.set_xlabel("State")
ax.set_title("Top Performing States")

st.subheader("📈 Transaction Growth Over Time")

trend = map_trans.groupby(["year","quarter"])["transaction_amount"].sum().reset_index()

trend["period"] = trend["year"].astype(str) + "-Q" + trend["quarter"].astype(str)

fig, ax = plt.subplots(figsize=(12,5))
ax.plot(trend["period"], trend["transaction_amount"], marker='o')

plt.xticks(rotation=45)
plt.xlabel("Year-Quarter")
plt.ylabel("Transaction Amount")
plt.title("UPI Transaction Growth")

st.pyplot(fig)

st.pyplot(fig)

st.subheader("📈 Yearly Transaction Growth")

yearly_growth = (
    map_trans.groupby("year")["transaction_amount"]
    .sum()
    .reset_index()
)

fig1, ax1 = plt.subplots()
ax1.plot(yearly_growth["year"], yearly_growth["transaction_amount"], marker="o")
ax1.set_xlabel("Year")
ax1.set_ylabel("Transaction Amount")

st.pyplot(fig1)

st.subheader("🏆 Top States by Transaction Amount")

state_contribution = (
    map_trans.groupby("state")["transaction_amount"]
    .sum()
    .reset_index()
    .sort_values("transaction_amount", ascending=False)
    .head(10)
)

fig2, ax2 = plt.subplots()
ax2.bar(state_contribution["state"], state_contribution["transaction_amount"])
plt.xticks(rotation=75)

st.pyplot(fig2)

st.subheader("👥 Transactions per User")

users = map_user.groupby("state")["registered_users"].sum().reset_index()
txns  = map_trans.groupby("state")["transaction_count"].sum().reset_index()

engagement = users.merge(txns, on="state")
engagement["transactions_per_user"] = engagement["transaction_count"] / engagement["registered_users"]

top_engaged = engagement.sort_values("transactions_per_user", ascending=False).head(10)

fig3, ax3 = plt.subplots()
ax3.bar(top_engaged["state"], top_engaged["transactions_per_user"])
plt.xticks(rotation=75)

st.pyplot(fig3)