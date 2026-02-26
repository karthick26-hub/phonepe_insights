import os
import json
import mysql.connector

# ---------------- MYSQL CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1234",
    database="phonepe_insights"
)

cursor = conn.cursor()

# ---------------- BASE FOLDER ----------------
base_path = r"C:\Users\karth\pulse\data\aggregated\transaction\country\india\state"#path for gathering the aggregated transaction data


for state in os.listdir(base_path):#loop 1 for state
    state_path = os.path.join(base_path, state)

    for year in os.listdir(state_path):#loop 2 for year
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):#loop 3 for quarter

            if file.endswith(".json"):#if the file is json then only read
                quarter = file.replace(".json", "")
                file_path = os.path.join(year_path, file)
                
                with open(file_path, "r") as f:#read the json file
                    data = json.load(f)

                try:#to check if transaction data is there or not
                    transactions = data["data"]["transactionData"]

                    for t in transactions:#loop 4 for transaction data
                        name = t["name"]

                        for inst in t["paymentInstruments"]:
                            count = inst["count"]
                            amount = inst["amount"]

                            cursor.execute("""
                                INSERT INTO aggregated_transaction
                                (state, year, quarter, transaction_type, transaction_count, transaction_amount)
                                VALUES (%s, %s, %s, %s, %s, %s)
                            """, (state, int(year), int(quarter), name, count, amount))

                except KeyError as e:
                    print(f"KeyError in file: {file_path}")
                    print(e)
                    

conn.commit()
cursor.close()
conn.close()

print("data inserted successfully!")



