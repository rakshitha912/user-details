import pandas as pd
import mysql.connector
import time
from mysql.connector import Error

def create_connection():
    """Create a MySQL connection."""
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rakshitha@03",   # ✅ Your working password
            database="signin_details"  # ✅ Ensure this DB exists
        )
        if conn.is_connected():
            print("✅ Connected to MySQL successfully.")
        return conn
    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        return None


def main():
    conn = create_connection()
    if conn is None:
        return
    cursor = conn.cursor()

    # ================================
    # 1️⃣ Load Excel File
    # ================================
    excel_path = "company_uid_data_10000rows.xlsx"
    df = pd.read_excel(excel_path)
    print(f"✅ Loaded {len(df)} rows from Excel.")

    # ================================
    # 2️⃣ Create Tables
    # ================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS uid_info (
      id INT AUTO_INCREMENT PRIMARY KEY,
      company VARCHAR(100),
      topic VARCHAR(500),
      peroid VARCHAR(100),
      UID VARCHAR(250),
      value TEXT,
      access VARCHAR(100),
      unit VARCHAR(50),
      StandardUnit VARCHAR(50)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS uid_info2 (
      id INT AUTO_INCREMENT PRIMARY KEY,
      company VARCHAR(100),
      topic VARCHAR(500),
      peroid VARCHAR(100),
      UID VARCHAR(250),
      value TEXT,
      access VARCHAR(100),
      unit VARCHAR(50),
      StandardUnit VARCHAR(50)
    )
    """)

    # --- Step 2: Create index on uid_info safely ---
    try:
        # ✅ Drop old index if it exists
        cursor.execute("DROP INDEX idx_uid ON uid_info")
        print("🗑️ Dropped existing index idx_uid.")
    except mysql.connector.Error as e:
        print(f"⚠️ No old index to drop: {e}")

    try:
        cursor.execute("CREATE INDEX idx_uid ON uid_info (UID)")
        print("✅ New index created successfully on uid_info (UID).")
    except mysql.connector.Error as e:
        print(f"⚠️ Index creation failed: {e}")

    conn.commit()
    print("✅ Tables created successfully.")

    # ================================
    # 3️⃣ Insert Data
    # ================================
    print("⏳ Inserting data... this may take a minute.")

    insert_query = """
    INSERT INTO uid_info (company, topic, peroid, UID, value, access, unit, StandardUnit)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    insert_query2 = insert_query.replace("uid_info", "uid_info2")

    for _, row in df.iterrows():
        data = (
            row["company"],
            row["topic"],
            row["peroid"],
            row["UID"],
            row["value"],
            row["access"],
            row["unit"],
            row["StandardUnit"]
        )
        cursor.execute(insert_query, data)
        cursor.execute(insert_query2, data)

    conn.commit()
    print("✅ Data inserted successfully!")

    # ================================
    # 4️⃣ Pick a test UID
    # ================================
    test_uid = df["UID"].iloc[len(df)//2]
    print(f"🔍 Testing lookup performance for UID: {test_uid}")

    # ================================
    # 5️⃣ Measure query times
    # ================================
    start = time.time()
    cursor.execute("SELECT * FROM uid_info WHERE UID = %s", (test_uid,))
    cursor.fetchall()   # ✅ clear unread results
    indexed_time = time.time() - start

    start = time.time()
    cursor.execute("SELECT * FROM uid_info2 WHERE UID = %s", (test_uid,))
    cursor.fetchall()   # ✅ clear unread results
    nonindexed_time = time.time() - start

    print("\n===============================")
    print(f"Indexed Query Time    : {indexed_time:.6f} seconds")
    print(f"Non-Indexed Query Time: {nonindexed_time:.6f} seconds")
    print("===============================")

    cursor.close()
    conn.close()
    print("✅ Connection closed.")


if __name__ == "__main__":
    main()
