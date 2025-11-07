python index.py

>>
✅ Connected to MySQL successfully.
✅ Loaded 10000 rows from Excel.
⚠️ No old index to drop: 1091 (42000): Can't DROP 'idx_uid'; check that column/key exists
✅ New index created successfully on uid_info (UID).
✅ Tables created successfully.
⏳ Inserting data... this may take a minute.
✅ Data inserted successfully!
🔍 Testing lookup performance for UID: NameOfTheCompany-ICYMain

===============================
Indexed Query Time    : 0.018527 seconds
Non-Indexed Query Time: 0.025627 seconds
===============================
✅ Connection closed.
