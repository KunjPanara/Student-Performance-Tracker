# 📊 Student Performance & Attendance Tracker

A Streamlit-based web application that analyzes **student academic
performance** and **attendance data** using visually rich charts and
interactive dashboards.

This tool helps educators, students, and academic administrators quickly
understand academic trends, attendance patterns, and individual
subject-wise performance.

------------------------------------------------------------------------

## 🚀 Features

### **1. Performance Analysis**

-   Imports and processes *COMPILE_MARKSHEET_SEM_3.csv*\
-   Displays:
    -   Subject-wise marks
    -   Total & overall performance
    -   Comparative analysis using charts (Matplotlib)
-   Handles missing/invalid values (e.g., AB, Bonus)

### **2. Attendance Analysis**

-   Reads *SY CE_IT-1_Attendance Bonus_Report_SEM-3_Batch-2023.csv*
-   Shows:
    -   Lecture-wise attendance
    -   Total attended vs total lectures
    -   Attendance % visualization
-   Supports multiple subjects

### **3. Interactive UI**

-   Sidebar navigation\
-   Clean Streamlit layout (`wide` view)\
-   Intuitive charts and tables

------------------------------------------------------------------------

## 🗂️ Project Structure

    Student Performance Tracker/
    │
    ├── main_app.py                       # Main Streamlit entry point
    ├── n1.py                             # Performance analysis module
    ├── n2.py                             # Attendance analysis module
    │
    ├── COMPILE_MARKSHEET_SEM_3.csv       # Performance dataset
    ├── SY CE_IT-1_Attendance...csv       # Attendance dataset
    │
    └── Student-Performance-Tracker_Final.pptx  # Presentation/documentation

------------------------------------------------------------------------

## 🛠️ Technologies Used

-   **Python**
-   **Streamlit**
-   **Matplotlib**
-   **NumPy**
-   **CSV processing**

------------------------------------------------------------------------

## ▶️ How to Run the Project

### **1. Clone the repository**

``` bash
git clone https://github.com/<your-username>/Student-Performance-Tracker.git
cd Student-Performance-Tracker
```

### **2. Install dependencies**

``` bash
pip install -r requirements.txt
```

### **3. Run the Streamlit application**

``` bash
streamlit run main_app.py
```

------------------------------------------------------------------------

## 📄 Future Improvements

-   Add machine learning based performance prediction\
-   Add login/authentication for students & faculty\
-   Add dynamic CSV upload\
-   Export reports as PDF

------------------------------------------------------------------------