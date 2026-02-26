import os
import json
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1234",
    database="phonepe_insights"
)

cursor = conn.cursor()

base_path = r"C:/Users/karth/pulse/data/aggregated/insurance/country/india/state"#path for gathering the state data

for state in os.listdir(base_path):#loop 1 for state
    state_path = os.path.join(base_path, state)

    for year in os.listdir(state_path):#loop 2 for year
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):#loop 3 for quarter

            if file.endswith(".json"):
                quarter = file.replace(".json", "")
                file_path = os.path.join(year_path, file)

                with open(file_path, "r") as f:
                    data = json.load(f)

                try:
                    insurances = data["data"]["transactionData"]

                    for i in insurances:#loop 4 insurance data
                        for inst in i["paymentInstruments"]:
                            count = inst["count"]
                            amount = inst["amount"]

                            cursor.execute("""
                                INSERT INTO aggregated_insurance
                                (state, year, quarter, policies_sold, premium_amount)
                                VALUES (%s, %s, %s, %s, %s)
                            """, (state, int(year), int(quarter), count, amount))

                except Exception as e:
                    print("Error in:", file_path)
                    print(e)

conn.commit()
cursor.close()
conn.close()

print("All data inserted!")
