import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILE = "grievances.csv"

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "RegNo", "Category", "Description", "Date", "Status"])

def generate_id():
    return "GRV" + str(int(datetime.now().timestamp()))

def submit_grievance():
    categories = ["Academic", "Examination", "Hostel", "Transport", "Administration", "Others"]

    name = input("Enter Name: ")
    reg = input("Enter Reg No: ")

    print("\nSelect Category:")
    for i in range(len(categories)):
        print(i+1, ".", categories[i])

    choice = int(input("Enter choice (1-6): "))

    if 1 <= choice <= len(categories):
        category = categories[choice - 1]
    else:
        print("Invalid choice! Default set to Others")
        category = "Others"

    desc = input("Enter Description: ")

    gid = generate_id()
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([gid, name, reg, category, desc, date, "Submitted"])

    print("\n Grievance Submitted Successfully!")
    print("Your Grievance ID:", gid)

def view_grievances():
    with open(FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def update_status():
    statuses = ["Submitted", "Under Review", "In Process", "Resolved", "Rejected"]

    gid = input("Enter Grievance ID: ")

    print("\nSelect New Status:")
    for i in range(len(statuses)):
        print(i+1, ".", statuses[i])

    choice = int(input("Enter choice (1-5): "))

    if 1 <= choice <= len(statuses):
        new_status = statuses[choice - 1]
    else:
        print("Invalid choice! Default set to Submitted")
        new_status = "Submitted"

    rows = []
    found = False

    with open(FILE, "r") as file:
        reader = csv.reader(file)
        header = next(reader)
        rows.append(header)

        for row in reader:
            if row[0] == gid:
                row[6] = new_status
                found = True
            rows.append(row)

    with open(FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    if found:
        print("\n Status Updated Successfully!")
    else:
        print("\n Grievance ID Not Found!")

def track_grievance():
    gid = input("Enter Grievance ID: ")

    with open(FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == gid:
                print("\n Details:", row)
                return

    print(" No record found!")

def analyze_data():
    df = pd.read_csv(FILE)

    print("\nTotal Grievances:", len(df))
    print("\nCategory Count:\n", df["Category"].value_counts())
    print("\nStatus Count:\n", df["Status"].value_counts())

def show_graph():
    df = pd.read_csv(FILE)

    all_categories = ["Academic", "Examination", "Hostel", "Transport", "Administration", "Others"]

    category_count = df["Category"].value_counts().reindex(all_categories, fill_value=0)

    category_count.plot(kind="bar")

    plt.title("All Types of Grievances")
    plt.xlabel("Category")
    plt.ylabel("Number of Grievances")

    plt.show()
    # 2. PIE CHART
    df["Status"].value_counts().plot(kind="pie", autopct='%1.1f%%')
    plt.title("Grievance Status Distribution")
    plt.ylabel("")
    plt.show()

    category_codes = df["Category"].astype("category").cat.codes

    plt.hist(category_codes, bins=len(df["Category"].unique()))
    plt.title("Distribution of Grievances")
    plt.xlabel("Category Codes")
    plt.ylabel("Frequency")
    plt.show()

    status_count = df["Status"].value_counts()

    status_count.plot(kind="bar")

    plt.title("Grievances by Status")
    plt.xlabel("Status")
    plt.ylabel("Count")

    plt.show()
def menu():
    while True:
        print("\n====== STUDENT GRIEVANCE SYSTEM ======")
        print("1. Submit Grievance")
        print("2. View All Grievances")
        print("3. Update Status (Admin)")
        print("4. Track Grievance")
        print("5. Analytics")
        print("6. Show Graph")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            submit_grievance()
        elif choice == "2":
            view_grievances()
        elif choice == "3":
            update_status()
        elif choice == "4":
            track_grievance()
        elif choice == "5":
            analyze_data()
        elif choice == "6":
            show_graph()
        elif choice == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


menu()