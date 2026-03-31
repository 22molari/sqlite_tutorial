import sqlite3
conn = sqlite3.connect('hotel_data.db')
c = conn.cursor()
c.execute("SELECT FIND, FNAME FROM hotel")

# Fetch and print each row
print("Food ID and Name:\n")
for row in c.fetchall():
    print(f"Food ID: {row[0]}, Name: {row[1]}")

conn.close()