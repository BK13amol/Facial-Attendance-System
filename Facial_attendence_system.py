"""
Facial Attendance System
------------------------
A Python application that uses face recognition (OpenCV + dlib)
to automate attendance marking. Each class has:
    - A dataset folder (student face images).
    - An Excel file for attendance records.

Features:
    ✅ Register new students with Roll No + Name.
    ✅ Mark attendance via webcam (Present/Absent).
    ✅ Maintain attendance in Excel (with date-wise records).
    ✅ Auto-manage multiple classes in "classes/" directory.

Author: Your Name
GitHub: your-repo-link
"""

import cv2
import os
import face_recognition
import numpy as np
import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime
from openpyxl import Workbook, load_workbook


# -------------------------------------------------------------------
# Excel File Management
# -------------------------------------------------------------------

def initialize_excel(class_file, students):
    """
    Creates a new Excel file if it does not exist.
    Adds Roll Number and Name columns with student data.
    """
    if not os.path.exists(class_file):
        wb = Workbook()
        ws = wb.active
        ws.title = "Attendance"
        ws.append(["Roll No", "Name"])  # header row

        # Add all students to Excel
        for roll, name in students:
            ws.append([roll, name])

        wb.save(class_file)


def update_attendance(class_file, present_rolls):
    """
    Marks attendance in the Excel file.
    - Creates a new date column if not already present.
    - Marks "Present" for detected students, "Absent" for others.
    """
    today = datetime.now().strftime("%Y-%m-%d")

    wb = load_workbook(class_file)
    ws = wb.active

    # Check if today's date column exists
    if today not in [cell.value for cell in ws[1]]:
        ws.cell(row=1, column=ws.max_column + 1).value = today

    # Find today's column index
    date_col = [cell.value for cell in ws[1]].index(today) + 1

    # Mark attendance for each student
    for row in range(2, ws.max_row + 1):
        roll = ws.cell(row=row, column=1).value
        if roll in present_rolls:
            ws.cell(row=row, column=date_col).value = "Present"
        else:
            ws.cell(row=row, column=date_col).value = "Absent"

    wb.save(class_file)


# -------------------------------------------------------------------
# Face Recognition Functions
# -------------------------------------------------------------------

def load_faces(dataset_path):
    """
    Loads all student face encodings from the dataset folder.
    Each image must follow format: RollNo_Name.jpg
    """
    encodings, roll_numbers, names = [], [], []

    for file in os.listdir(dataset_path):
        if file.endswith(".jpg") or file.endswith(".png"):
            path = os.path.join(dataset_path, file)

            # Load image and encode face
            img = face_recognition.load_image_file(path)
            enc = face_recognition.face_encodings(img)

            if len(enc) > 0:  # ensure at least one face detected
                encoding = enc[0]

                # Parse Roll No and Name from filename
                roll, name = file.split("_", 1)
                name = name.replace("-", " ").split(".")[0]

                encodings.append(encoding)
                roll_numbers.append(roll)
                names.append(name)

    return encodings, roll_numbers, names


def take_attendance(encodings, roll_numbers, names, class_file):
    """
    Uses webcam to detect faces and mark attendance.
    Press 'Q' to stop the webcam feed.
    """
    cap = cv2.VideoCapture(0)
    present = set()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Resize frame for faster processing
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Detect faces and encode them
        faces = face_recognition.face_locations(rgb_small)
        encs = face_recognition.face_encodings(rgb_small, faces)

        # Compare detected faces with known encodings
        for enc, loc in zip(encs, faces):
            matches = face_recognition.compare_faces(encodings, enc)
            face_dist = face_recognition.face_distance(encodings, enc)
            best_match = np.argmin(face_dist)

            if matches[best_match]:
                roll = roll_numbers[best_match]
                name = names[best_match]
                present.add(roll)

                # Draw rectangle and label around the face
                y1, x2, y2, x1 = [v * 4 for v in loc]
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, f"{roll} {name}", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.imshow("Attendance", frame)

        # Quit when 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    # Update attendance in Excel
    update_attendance(class_file, present)


# -------------------------------------------------------------------
# Student Registration
# -------------------------------------------------------------------

def register_student(dataset_path):
    """
    Captures a new student's photo and saves it in the dataset.
    File format: RollNo_Name.jpg
    """
    roll = simpledialog.askstring("Input", "Enter Roll Number:")
    name = simpledialog.askstring("Input", "Enter Full Name (use spaces):")

    if not roll or not name:
        messagebox.showerror("Error", "Roll Number and Name required!")
        return

    # Save image as RollNo_Name.jpg
    save_name = f"{roll}_{name.replace(' ', '-')}.jpg"
    save_path = os.path.join(dataset_path, save_name)

    cap = cv2.VideoCapture(0)
    messagebox.showinfo("Capture", "Press 'C' to capture photo, 'Q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Register Student", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('c'):  # Save photo
            cv2.imwrite(save_path, frame)
            messagebox.showinfo("Saved", f"Student {roll} - {name} registered!")
            break
        elif key == ord('q'):  # Quit without saving
            break

    cap.release()
    cv2.destroyAllWindows()


# -------------------------------------------------------------------
# Class Management
# -------------------------------------------------------------------

def ensure_class_structure(class_name):
    """
    Ensures the class folder structure exists.
    Returns dataset folder path and Excel file path.
    """
    base_dir = "classes"
    class_dir = os.path.join(base_dir, class_name)
    dataset_path = os.path.join(class_dir, "dataset")
    excel_file = os.path.join(class_dir, f"{class_name}_attendance.xlsx")

    os.makedirs(dataset_path, exist_ok=True)
    return dataset_path, excel_file


# -------------------------------------------------------------------
# Tkinter User Interface
# -------------------------------------------------------------------

def start_ui():
    """
    Main Tkinter UI for the Attendance System.
    Provides buttons for marking attendance and registering students.
    """
    root = tk.Tk()
    root.title("Facial Attendance System")
    root.geometry("400x350")

    def select_class():
        """Prompt user to enter/select class name."""
        class_name = simpledialog.askstring("Class", "Enter Class Name:")
        if not class_name:
            return None, None
        dataset_path, excel_file = ensure_class_structure(class_name)
        return dataset_path, excel_file

    def mark_attendance():
        """Start attendance marking process for selected class."""
        dataset_path, class_file = select_class()
        if not dataset_path:
            return

        encs, rolls, names = load_faces(dataset_path)
        if not encs:
            messagebox.showerror("Error", "No valid student images found!")
            return

        students = list(zip(rolls, names))
        initialize_excel(class_file, students)

        take_attendance(encs, rolls, names, class_file)
        messagebox.showinfo("Done", "Attendance Recorded Successfully!")

    def register_new():
        """Register a new student for the selected class."""
        dataset_path, _ = select_class()
        if not dataset_path:
            return
        register_student(dataset_path)

    # --- UI Layout ---
    tk.Label(root, text="Facial Attendance System", font=("Arial", 16)).pack(pady=20)
    tk.Button(root, text="Mark Attendance", command=mark_attendance, width=20, height=2).pack(pady=10)
    tk.Button(root, text="Register New Student", command=register_new, width=20, height=2).pack(pady=10)

    root.mainloop()


# -------------------------------------------------------------------
# Run Program
# -------------------------------------------------------------------

if __name__ == "__main__":
    start_ui()
