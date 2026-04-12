import mysql.connector

# Create connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Subbu110@",
    database="food_donation_db"  # optional
)

print("Connected successfully!")
