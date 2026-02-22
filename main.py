
from register import register_student
from recognize import start_attendance
from report import generate_report

def main():
    while True:
        print("\n--- Smart Attendance System ---")
        print("1. Register Student")
        print("2. Start Attendance")
        print("3. Generate Report")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            register_student()
        elif choice == "2":
            start_attendance()
        elif choice == "3":
            generate_report()
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
