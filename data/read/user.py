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

base_path = r"C:/Users/karth/pulse/data/aggregated/user/country/india/state"#path for gathering the aggregated user data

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
                    registered = data["data"]["aggregated"]["registeredUsers"]
                    opens = data["data"]["aggregated"]["appOpens"]

                    cursor.execute("""
                        INSERT INTO aggregated_user
                        (state, year, quarter, registered_users, app_opens)
                        VALUES (%s, %s, %s, %s, %s)
                    """, (state, int(year), int(quarter), registered, opens))

                except Exception as e:#to catch any exception and print the file path and error
                    print("Error in:", file_path)
                    print(e)

conn.commit()
cursor.close()
conn.close()

print("All aggregated_user data inserted!")
