import json
import os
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
base_path = "C:/Users/karth/pulse/data/map/insurance/country/india/state"#path for gathering the map insurance data

# ---------------- LOOP STATES ----------------
for state in os.listdir(base_path):#loop 1 for state
    state_path = os.path.join(base_path, state)

    if not os.path.isdir(state_path):#to check if it is a directory or not
        continue

    # ---------------- LOOP YEARS ----------------
    for year in os.listdir(state_path):#loop 2 for year
        year_path = os.path.join(state_path, year)

        if not os.path.isdir(year_path):#to check if it is a directory or not
            continue

        # ---------------- LOOP QUARTERS ----------------
        for file in os.listdir(year_path):#loop 3 for quarter

            if not file.endswith(".json"):#to check if the file is json or not
                continue

            quarter = file.replace(".json", "")#remove .json from file name to get quarter
            file_path = os.path.join(year_path, file)

            # -------- READ JSON --------
            with open(file_path, "r") as f:#read the json file
                data = json.load(f)

            try:
                points = data["data"]["data"]
            except:
                continue

            # points contains {columns:[], data:[[]]}
            actual_data = points["data"]

            # -------- INSERT EACH ROW --------
            for row in actual_data:#loop 4 for each row in data
                lat = row[0]
                lng = row[1]
                count = row[2]
                district = row[3]

                cursor.execute("""
                    INSERT INTO map_insurance
                    (state, year, quarter, district, lat, lng, count)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """, (state, year, quarter, district, lat, lng, count))

            print(f"Inserted -> {state} {year} Q{quarter}")

# ---------------- COMMIT & CLOSE ----------------
conn.commit()
cursor.close()
conn.close()

print(" MAP INSURANCE DATA INSERTED SUCCESSFULLY")
