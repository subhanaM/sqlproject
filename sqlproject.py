import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="drbsc",
    database="electricity"
)

cursor = conn.cursor()

while True:
    print("\n1. Add")
    print("2. View")
    print("3. Total Units")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        name = input("Name: ")
        hours = float(input("Hours: "))
        power = float(input("Power (watts): "))

        cursor.execute(
            "INSERT INTO usage_data (name, hours, power) VALUES (%s, %s, %s)",
            (name, hours, power)
        )
        conn.commit()
        print("Saved!")

    elif choice == '2':
        cursor.execute("SELECT * FROM usage_data")
        for row in cursor.fetchall():
            print(row)

    elif choice == '3':
        cursor.execute("SELECT hours, power FROM usage_data")
        total = 0
        for h, p in cursor.fetchall():
            total += (h * p) / 1000
        print("Total Units:", round(total, 2), "kWh")

    elif choice == '4':
        break

    else:
        print("Invalid choice")

cursor.close()
conn.close()