#  Smart Attendance System (Face Recognition)

##  Project Overview

This project focuses on developing a real-time **face recognition-based attendance system** using computer vision and machine learning techniques. It leverages **OpenCV for face detection** and **K-Nearest Neighbors (KNN)** for face recognition to automatically mark attendance.
The goal is to build an efficient, contactless, and reliable system that reduces manual effort and improves accuracy in attendance tracking.

---

##  Problem Statement

Traditional attendance systems are time-consuming and prone to errors. Common issues include:

* Proxy attendance (students marking attendance for others)
* Manual record maintenance errors
* Time inefficiency in large classrooms
* Lack of automation
* Also to make sure that student are coming in time

This project aims to solve these problems by introducing an **automated face recognition-based attendance system**.

---

##  Data Collection

* Captured face images of individuals using a webcam
* Stored face data in `.pkl` format
* Maintained corresponding labels (names)
* Created dataset for training the KNN model

---

##  Machine Learning Model

* Used **K-Nearest Neighbors (KNN)** for face classification
* Extracted facial features from images
* Trained model on collected face dataset
* Performed real-time prediction for attendance marking

---

##  Application Features

* Real-time face detection using OpenCV
* Face recognition using trained KNN model
* Automatic attendance marking with timestamp
* Stores attendance in CSV files
* Simple UI using Streamlit

---

##  How It Works

1. Capture face data of users
2. Train KNN model on the dataset
3. Detect faces using Haar Cascade (OpenCV)
4. Recognize faces in real-time
5. Mark attendance with date and time

---

##  Testing & Evaluation

* Tested system in real-time environment
* Verified recognition accuracy for known faces
* Ensured proper attendance logging
* Improved performance by tuning KNN parameters

---

##  Results

* Successfully automated attendance process
* Reduced manual effort and proxy attendance
* Achieved reliable face recognition under normal conditions

---

##  User Benefits

This system helps in:

* Saving time during attendance
* Preventing proxy attendance
* Maintaining accurate records
* Enabling contactless attendance system

---

##  Technologies Used

* 🐍 Python
* 👁️ OpenCV
* 🤖 KNN Algorithm
* 📊 NumPy & Pandas
* 🌐 Streamlit

---

##  Future Improvements

* Improve accuracy using Deep Learning (CNN, FaceNet)
* Add database integration (MySQL/MongoDB)
* Deploy as a web application
* Add multi-face tracking and logging
* Develop mobile application

