import os
import csv

def generate_report():
    folder = "attendance_records"

    if not os.path.exists(folder):
        print("No attendance records found")
        return

    total_days = {}

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        with open(file_path, "r") as f:
            reader = csv.reader(f)
            present_today = set()

            for row in reader:
                if len(row) > 0:
                    name = row[0].strip()
                    present_today.add(name)

            for name in present_today:
                total_days[name] = total_days.get(name, 0) + 1

    print("\n====== Attendance Report ======")

    if not total_days:
        print("No attendance data available.")
        return

    for name in sorted(total_days):
        print(f"{name} - Total Days Present: {total_days[name]}")