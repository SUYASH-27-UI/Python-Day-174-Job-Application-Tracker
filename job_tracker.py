import sqlite3

conn = sqlite3.connect("jobs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT,
    role TEXT,
    status TEXT
)
""")

conn.commit()


def add_application():
    company = input("Enter company name: ")
    role = input("Enter job role: ")
    status = input("Enter status (Applied/Interview/Rejected): ")

    cursor.execute("""
    INSERT INTO applications (company, role, status)
    VALUES (?, ?, ?)
    """, (company, role, status))

    conn.commit()
    print("Application added successfully!")


def view_applications():
    cursor.execute("SELECT * FROM applications")
    records = cursor.fetchall()

    if not records:
        print("No applications found.")
        return

    for record in records:
        print(record)


def search_application():
    company = input("Enter company name to search: ")

    cursor.execute(
        "SELECT * FROM applications WHERE company LIKE ?",
        ('%' + company + '%',)
    )

    records = cursor.fetchall()

    if records:
        for record in records:
            print(record)
    else:
        print("Application not found.")


def update_status():
    job_id = int(input("Enter application ID: "))
    status = input("Enter new status: ")

    cursor.execute("""
    UPDATE applications
    SET status = ?
    WHERE id = ?
    """, (status, job_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Status updated successfully!")
    else:
        print("Application ID not found.")


while True:
    print("\n===== JOB APPLICATION TRACKER =====")
    print("1. Add Application")
    print("2. View Applications")
    print("3. Search Application")
    print("4. Update Status")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_application()

    elif choice == "2":
        view_applications()

    elif choice == "3":
        search_application()

    elif choice == "4":
        update_status()

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")

conn.close()
