import cv2
import os
import csv
import time
from datetime import datetime

def mark_attendance(name):
    date = datetime.now().strftime("%Y-%m-%d")
    time_now = datetime.now().strftime("%H:%M:%S")

    os.makedirs("attendance_records", exist_ok=True)
    file_path = f"attendance_records/{date}.csv"

    already_marked = False

    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) > 0 and name == row[0]:
                    already_marked = True
                    break

    if not already_marked:
        with open(file_path, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, time_now])
        print(f"Attendance marked for {name}")
    else:
        print(f"{name} already marked today")


def start_attendance():
    cam = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    start_time = time.time()
    print("Attendance started...")

    while True:
        ret, frame = cam.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) > 0:
            start_time = time.time()

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

                name = input("Enter student name: ").strip()

                if name != "":
                    mark_attendance(name)
                else:
                    print("Invalid name")

                break   # prevent multiple input loop

        else:
            if time.time() - start_time > 10:
                print("No face detected for 10 seconds. Stopping...")
                break

        cv2.imshow("Attendance", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()