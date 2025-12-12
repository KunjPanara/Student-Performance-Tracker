import streamlit as st
import csv
import numpy as np
import matplotlib.pyplot as plt

def load_attendance_data():
    # for attendance data
    try:
        data = []
        with open("SY CE_IT-1_Attendance Bonus_Report_SEM-3_Batch-2023.csv", 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            # Skip header rows
            for _ in range(12):  # Skip first 12 rows of headers
                next(csv_reader)
            
            for row in csv_reader:
                if len(row) > 30: 
                    try:
                        student_dict = {
                            'Roll No': row[0].strip() if row[0] else '',
                            'Division': row[1].strip() if row[1] else '',
                            'Branch': row[2].strip() if row[2] else '',
                            'Enrollment Number': row[3].strip() if row[3] else '',
                            'NAME': row[4].strip() if row[4] else '',
                            'Attendance': {
                                'DE': {
                                    'Total Attended': float(row[6]) if row[6].strip() and row[6].strip() not in ['AB', 'Bonus'] else 0,
                                    'Total Lecture': float(row[7]) if row[7].strip() and row[7].strip() not in ['AB', 'Bonus'] else 0,
                                    'Overall': float(row[8]) if row[8].strip() and row[8].strip() not in ['AB', 'Bonus'] else 0
                                },
                                'FSD-1': {
                                    'Total Attended': float(row[9]) if row[9].strip() and row[9].strip() not in ['AB', 'Bonus'] else 0,
                                    'Total Lecture': float(row[10]) if row[10].strip() and row[10].strip() not in ['AB', 'Bonus'] else 0,
                                    'Overall': float(row[11]) if row[11].strip() and row[11].strip() not in ['AB', 'Bonus'] else 0
                                },
                                'PS': {
                                    'Total Attended': float(row[12]) if row[12].strip() and row[12].strip() not in ['AB', 'Bonus'] else 0,
                                    'Total Lecture': float(row[13]) if row[13].strip() and row[13].strip() not in ['AB', 'Bonus'] else 0,
                                    'Overall': float(row[14]) if row[14].strip() and row[14].strip() not in ['AB', 'Bonus'] else 0
                                },
                                'Python-1': {
                                    'Total Attended': float(row[15]) if row[15].strip() and row[15].strip() not in ['AB', 'Bonus'] else 0,
                                    'Total Lecture': float(row[16]) if row[16].strip() and row[16].strip() not in ['AB', 'Bonus'] else 0,
                                    'Overall': float(row[17]) if row[17].strip() and row[17].strip() not in ['AB', 'Bonus'] else 0
                                },
                                'ETC': {
                                    'Total Attended': float(row[18]) if row[18].strip() and row[18].strip() not in ['AB', 'Bonus'] else 0,
                                    'Total Lecture': float(row[19]) if row[19].strip() and row[19].strip() not in ['AB', 'Bonus'] else 0,
                                    'Overall': float(row[20]) if row[20].strip() and row[20].strip() not in ['AB', 'Bonus'] else 0
                                }
                            },
                            'Overall': {
                                'Lectures Attended': float(row[23]) if row[23].strip() and row[23].strip() not in ['AB', 'Bonus'] else 0,
                                'Total Lectures': float(row[25]) if row[25].strip() and row[25].strip() not in ['AB', 'Bonus'] else 0,
                                'Overall %': float(row[30]) if row[30].strip() and row[30].strip() not in ['AB', 'Bonus'] else 0
                            },
                            'Bonus': {
                                'Marks': float(row[28]) if row[28].strip() and row[28].strip() not in ['AB', 'Bonus'] else 0,
                                'Innovation': float(row[30]) if row[30].strip() and row[30].strip() not in ['AB', 'Bonus'] else 0,
                                'Net': float(row[31]) if row[31].strip() and row[31].strip() not in ['AB', 'Bonus'] else 0
                            }
                        }
                        
                        if student_dict['NAME'] and student_dict['Enrollment Number']:
                            data.append(student_dict)
                    except (ValueError, IndexError) as e:
                        # Skip rows that can't be properly scanned
                        continue
        
        return data
    except Exception as e:
        st.error(f"Error reading CSV file: {str(e)}")
        return []

def main():
    st.title("Student Attendance Analysis")
    
    data = load_attendance_data()
    
    if not data:
        st.error("No data available. Please check if the CSV file is present and properly formatted.")
        return

    # Search functionality
    search_term = st.text_input("Search by Name or Enrollment Number:")
    
    if search_term:
        filtered_data = [
            student for student in data
            if search_term.lower() in student['NAME'].lower() or
               search_term.lower() in student['Enrollment Number'].lower()
        ]
        
        if filtered_data:
            if len(filtered_data) == 1:
                student = filtered_data[0]
                
                # Display student info
                st.header(f"Attendance Report for {student['NAME']}")
                st.subheader(f"Enrollment: {student['Enrollment Number']} | Division: {student['Division']} | Roll No: {student['Roll No']}")
                
                # Overall attendance metrics
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric(
                        "Overall Attendance",
                        f"{student['Overall']['Overall %']:.1f}%",
                        f"{int(student['Overall']['Lectures Attended'])}/{int(student['Overall']['Total Lectures'])} lectures"
                    )
                with col2:
                    st.metric(
                        "Attendance Bonus",
                        f"{student['Bonus']['Net']} marks",
                        f"Innovation: {student['Bonus']['Innovation']}"
                    )
                
                # Subject-wise attendance
                st.subheader("Subject-wise Attendance")
                subjects = list(student['Attendance'].keys())
                attendance_percentages = [student['Attendance'][subject]['Overall'] for subject in subjects]
                
                # Create a bar graph using matplotlib and numpy
                plt.figure(figsize=(10, 5))
                x_pos = np.arange(len(subjects))
                plt.bar(x_pos, attendance_percentages, color='blue', alpha=0.7)
                plt.xticks(x_pos, subjects)
                plt.ylabel("Attendance Percentage")
                plt.title(f"Subject-wise Attendance for {student['NAME']}")
                plt.ylim(0, 100)  # Assuming attendance is out of 100%
                st.pyplot(plt)

                # Display per-subject attendance details in a table format
                st.subheader("Detailed Attendance per Subject")
                attendance_table = []
                for subject in subjects:
                    total_attended = student['Attendance'][subject]['Total Attended']
                    total_lecture = student['Attendance'][subject]['Total Lecture']
                    overall_percentage = student['Attendance'][subject]['Overall']
                    attendance_table.append({
                        "Subject": subject,
                        "Total Attended": total_attended,
                        "Total Lectures": total_lecture,
                        "Overall %": f"{overall_percentage:.1f}%"
                    })
                
                # Create a DataFrame for better display
                st.table(attendance_table)
                
            else:
                st.write(f"Found {len(filtered_data)} matching students:")
                for student in filtered_data:
                    st.write(f"- {student['NAME']} ({student['Enrollment Number']})")
        else:
            st.write("No matching students found.")
    else:
        st.write("Please enter a student name or enrollment number to view their attendance analysis.")

if __name__ == "__main__":
    main()
