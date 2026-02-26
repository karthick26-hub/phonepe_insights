import pandas as pd 
from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:root1234@localhost/phonepe_insights")

# load tables
map_trans = pd.read_sql("SELECT * FROM map_transaction", engine)#loading map transaction data from sql 
map_user = pd.read_sql("SELECT * FROM map_user", engine)#loading map user data from sql

print(map_trans.head())
print(map_user.head())

import matplotlib.pyplot as plt

# Yearly transaction growth
yearly_growth = (
    map_trans.groupby("year")["transaction_amount"]
    .sum()
    .reset_index()
)
#table 1 style
plt.figure(figsize=(8,5))
plt.plot(yearly_growth["year"], yearly_growth["transaction_amount"], marker="o")
plt.title("India Digital Payment Growth")
plt.xlabel("Year")
plt.ylabel("Transaction Amount")
plt.grid(True)

plt.show()

# Top states contribution
state_contribution = (
    map_trans.groupby("state")["transaction_amount"]
    .sum()
    .reset_index()
    .sort_values("transaction_amount", ascending=False)
    .head(10)
)
#tablle 2 
plt.figure(figsize=(10,5))
plt.bar(state_contribution["state"], state_contribution["transaction_amount"])
plt.xticks(rotation=75)
plt.title("Top 10 States by Transaction Amount")
plt.xlabel("State")
plt.ylabel("Transaction Amount")
plt.tight_layout()
plt.show()

# Engagement analysis
users = map_user.groupby("state")["registered_users"].sum().reset_index()
txns  = map_trans.groupby("state")["transaction_count"].sum().reset_index()

engagement = users.merge(txns, on="state")
engagement["transactions_per_user"] = engagement["transaction_count"] / engagement["registered_users"]

top_engaged = engagement.sort_values("transactions_per_user", ascending=False).head(10)
#table 3
plt.figure(figsize=(10,5))
plt.bar(top_engaged["state"], top_engaged["transactions_per_user"])
plt.xticks(rotation=75)
plt.title("Top States by User Engagement")
plt.xlabel("State")
plt.ylabel("Transactions per User")
plt.tight_layout()
plt.show()