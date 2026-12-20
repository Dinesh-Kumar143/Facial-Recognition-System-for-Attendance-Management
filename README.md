# Facial Recognition System for Attendance Management

A desktop attendance system built with Python and Tkinter. It detects and recognizes faces in real time via a webcam and automatically logs attendance, using MySQL for student records and OpenCV for face detection/recognition.

## Developed By

- Dinesh Kumar
- Ahmed Raza

## Features

- **Login** -- authentication screen backed by a MySQL `login_Data` database.
- **Student Data Management** -- register students (ID, roll number, name, department, course, year, etc.) and capture a face-image dataset for each student via webcam, using Haar Cascade face detection.
- **Train Data** -- trains an LBPH (Local Binary Patterns Histograms) face recognizer on the captured dataset and saves the model to `classifier.xml`, with a live progress bar during training.
- **Face Recognition / Attendance Marking** -- recognizes faces in real time from the webcam feed; on a confident match, looks up the student in the MySQL `face_recognizer` database and overlays their Student ID, Roll Number, Name, and Department on the video feed.
- **Automatic Attendance Logging** -- marks attendance to a daily CSV file (`attendance_Data/attendance_<date>.csv`), with duplicate-entry prevention so the same student isn't logged twice in one day.
- **Attendance Records** -- view logged attendance.
- **Developer Info / Help** -- in-app screens with project and developer information.
- Responsive, resizable Tkinter UI that scales to the screen resolution.

## Tech Stack

- **Python 3**
- **Tkinter** -- desktop GUI
- **OpenCV** (`opencv-contrib-python`) -- Haar Cascade for face detection, LBPH for face recognition
- **MySQL** (`mysql-connector-python`) -- student records and login data
- **Pillow (PIL)** -- image handling in the UI
- **NumPy** -- array operations for training data

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Main dashboard window; navigation to all modules |
| `login.py` | Login window and authentication |
| `student.py` | Student registration and face-dataset capture |
| `train.py` | Trains the LBPH classifier on the captured dataset |
| `face_recognition.py` | Real-time face recognition and attendance marking |
| `attendance.py` | View attendance records |
| `developer.py` | Developer info screen |
| `help.py` | Help/support screen |
| `haarcascade_frontalface_default.xml` | OpenCV Haar Cascade model (zipped in repo) |
| `classifier.xml` | Trained LBPH recognizer model (zipped in repo) |

## Setup

1. Install Python 3.8+.
2. Install dependencies:
   ```bash
   pip install opencv-contrib-python mysql-connector-python pillow numpy
   ```
3. Set up a local MySQL server and create the `face_recognizer` and `login_Data` databases (tables used: a `student` table with columns including `Student_id`, `Student_name`, `Roll`, `Dep`).
4. Update the MySQL host/user/password in `login.py`, `student.py`, and `face_recognition.py` to match your local setup.
5. Unzip `haarcascade_frontalface_default.zip` and `classifier.zip` in the project root if they aren't already extracted.
6. Run the app:
   ```bash
   python login.py
   ```

## Usage

1. Log in.
2. Register a student and capture their face dataset under **Student Data Management**.
3. Train the recognizer under **Train Data**.
4. Open **Face Recognition** to recognize faces live and mark attendance automatically; records are written to `attendance_Data/attendance_<date>.csv`.

## Note on Credentials

Database credentials in this repo are hardcoded for local development and testing. Replace them with environment variables or a config file before using this in any shared or production environment.

## Authors

- **Dinesh Kumar** -- [github.com/Dinesh-Kumar143](https://github.com/Dinesh-Kumar143)
- **Ahmed Raza**
