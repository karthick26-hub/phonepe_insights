import os
import json
import pandas as pd
import mysql.connector

# MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root1234",
    database="phonepe_insights"
)
cursor = conn.cursor()

path = r"C:\Users\karth\pulse\data\map\user\hover\country\india\state"#path for gathering the map user data

for state in os.listdir(path):#loop 1 for state
    state_path = os.path.join(path, state)

    for year in os.listdir(state_path):#loop 2 for year
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):#loop 3 for quarter
            if file.endswith(".json"):#if the file is json then only read
                quarter = file.strip(".json")#remove .json from file name to get quarter
                file_path = os.path.join(year_path, file)#get the full path

                data = json.load(open(file_path)) 

                if not data or data.get("data") is None:#to check if data is emty
                    continue

                if "hoverData" not in data["data"]:#ro chek hovwer data is there
                    continue

                districts = data["data"]["hoverData"]#district data

                for district, values in districts.items(): #loop 4 for district and values
                    users = values["registeredUsers"]
                    opens = values["appOpens"]

                    cursor.execute("""
                        INSERT INTO map_user
                        (state, year, quarter, district, registered_users, app_opens)
                        VALUES (%s,%s,%s,%s,%s,%s)
                    """, (state, year, quarter, district, users, opens))

conn.commit()
print("Map User Loaded")

path = r"C:\Users\karth\pulse\data\map\transaction\hover\country\india\state"#path for gathering the map transaction data

for state in os.listdir(path):#loop 1 for state
    state_path = os.path.join(path, state)#get the full path for state

    for year in os.listdir(state_path):#loop 2 for year
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):#loop 3 for quarter
            if file.endswith(".json"):#if the file is json then only read
                quarter = file.strip(".json")#remove .json from file name to get quarter
                file_path = os.path.join(year_path, file)#get the full path

                data = json.load(open(file_path))

                for district in data["data"]["hoverDataList"]:#loop 4 for district data
                    name = district["name"]
                    count = district["metric"][0]["count"]
                    amount = district["metric"][0]["amount"]

                    cursor.execute("""
                        INSERT INTO map_transaction
                        (state, year, quarter, district, transaction_count, transaction_amount)
                        VALUES (%s,%s,%s,%s,%s,%s)
                    """, (state, year, quarter, name, count, amount))

conn.commit()
print("Map Transaction Loaded")

path = r"C:\Users\karth\pulse\data\top\user\country\india\state"#path for gathering the top user data

for state in os.listdir(path):#loop 1 for state
    state_path = os.path.join(path, state)

    for year in os.listdir(state_path):#loop 2 for year
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):#loop 3 for quarter
            if file.endswith(".json"):
                quarter = file.strip(".json")
                file_path = os.path.join(year_path, file)

                data = json.load(open(file_path))

                if data["data"] is None:#to check if data is empty
                    continue

                for item in data["data"]["pincodes"]:#loop 4 for pincode data
                    name = item["name"]
                    users = item["registeredUsers"]

                    cursor.execute("""
                        INSERT INTO top_user
                        (state, year, quarter, name, registered_users)
                        VALUES (%s,%s,%s,%s,%s)
                    """, (state, year, quarter, name, users))

conn.commit()
print("Top User Loaded")

path = r"C:\Users\karth\pulse\data\top\transaction\country\india\state"#path for gathering the top transaction data

for state in os.listdir(path):#loop 1 for state
    state_path = os.path.join(path, state)

    for year in os.listdir(state_path):
        year_path = os.path.join(state_path, year)

        for file in os.listdir(year_path):#loop 3 for quarter
            if file.endswith(".json"):
                quarter = file.strip(".json")
                file_path = os.path.join(year_path, file)

                data = json.load(open(file_path))

                if data["data"] is None:#to check if data is empty
                    continue

                for item in data["data"]["pincodes"]:#loop 4 for pincode data
                    name = item.get("name") or item.get("entityName")
                    if name is None:
                        continue

                    count = item["metric"]["count"]
                    amount = item["metric"]["amount"]

                    cursor.execute("""
                        INSERT INTO top_transaction
                        (state, year, quarter, name, transaction_count, transaction_amount)
                        VALUES (%s,%s,%s,%s,%s,%s)
                    """, (state, year, quarter, name, count, amount))

conn.commit()
print("Top Transaction Loaded")