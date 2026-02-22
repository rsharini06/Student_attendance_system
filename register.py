import os
import cv2

def register_student():
    name = input("Enter student name: ")
    folder = f"students/{name}"
    os.makedirs(folder, exist_ok=True)

    cam = cv2.VideoCapture(0)

    print("Press 's' to capture photo")

    while True:
        ret, frame = cam.read()
        cv2.imshow("Register Student", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):   # Press S to save
            cv2.imwrite(f"{folder}/{name}.jpg", frame)
            print("Photo Saved Successfully!")
            break

        elif key == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    print("Registration Completed!")