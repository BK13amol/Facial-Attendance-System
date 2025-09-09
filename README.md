# 🎓 Facial Attendance System

[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)  
[![OpenCV](https://img.shields.io/badge/OpenCV-Enabled-green)](https://opencv.org/)  
[![face-recognition](https://img.shields.io/badge/Face_Recognition-dlib-orange)](https://github.com/ageitgey/face_recognition)  
[![Excel](https://img.shields.io/badge/Excel-openpyxl-lightgreen)](https://openpyxl.readthedocs.io/)  
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)  

A **Face Recognition-based Attendance System** built with **Python, OpenCV, and dlib**.  
The system automates attendance marking by recognizing student faces and maintaining records in **Excel files** for each class.  

---

## ✨ Features
- 📸 **Register Students** – Capture and save student face images with **Roll Number + Name**.  
- 👩‍🏫 **Mark Attendance** – Recognize faces in real-time and update **Present/Absent** status.  
- 📊 **Excel Reports** – Attendance stored date-wise in `.xlsx` files.  
- 🏫 **Multi-Class Support** – Each class has its own dataset and attendance file.  
- 🖥️ **User-Friendly UI** – Simple Tkinter interface.  

---

## 📂 Project Structure

facial-attendance-system/

│

├── attendance_system.py # Main program

├── requirements.txt # Python dependencies

├── README.md # Documentation

│

└── classes/ # Auto-created when you add a class

├── AI_Class1/

│ ├── dataset/ # Student images

│ │ ├── 22BAI10032_Bhushan-Kumar.jpg

│ │ ├── 22BAI10045_Ravi-Kumar.jpg

│ └── AI_Class1_attendance.xlsx

│

└── AI_Class2/

├── dataset/

└── AI_Class2_attendance.xlsx

---

## ⚡ Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/facial-attendance-system.git
   cd facial-attendance-system

2. Install dependencies:
   ```bash
   pip install -r requirements.txt

⚠️ If face-recognition fails, make sure you have CMake and dlib build tools installed.

Windows: Install Visual Studio Build Tools

Linux/Mac: 

    sudo apt-get install cmake g++ libopenblas-dev liblapack-dev

Run the application:
python Facial_attendance_system.py

---

##🖥️ Usage Guide

🔹 1. Register New Student

Click "Register New Student" in the UI.

Enter Roll Number and Full Name.

Webcam opens → press C to capture → photo saved in dataset folder.


🔹 2. Mark Attendance

Click "Mark Attendance" in the UI.

Enter the Class Name.

Webcam scans faces → recognized students marked Present, others as Absent.

Press Q to stop scanning.

Attendance auto-saved in Excel file:

classes/ClassName/ClassName_attendance.xlsx

📊 Excel Output Example

| Roll No    | Name          | 2025-09-07 | 2025-09-08 |
| ---------- | ------------- | ---------- | ---------- |
| 22BAI10852 | Bhushan Kumar | Present    | Absent     |
| 22BAI10045 | Ravi Kumar    | Absent     | Present    |

---

🛠️ Tech Stack

Python 3.8+

OpenCV
 – image/video capture

face_recognition
 – face detection & recognition

NumPy
 – numerical operations

openpyxl
 – Excel file management

Tkinter
 – GUI

 ---

 🚀 Future Improvements

🔐 Add Admin Login for security.

📤 Export reports in CSV/PDF format.

📈 Add Graphical Attendance Analytics (charts/graphs).

📷 Support multiple sample images per student for better accuracy.


 ---

 👨‍💻 Author

Developed by Bhushan Kumar
 ✨
