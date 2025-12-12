import streamlit as st
import csv
import matplotlib.pyplot as plt
import numpy as np

def load_data():
    """Load and preprocess the CSV data"""
    try:
        data = []
        with open("COMPILE_MARKSHEET_SEM_3.csv", 'r', encoding='utf-8') as file:
            # Skip first 6 rows (header information)
            for _ in range(6):
                next(file)
            
            # Read the actual data rows
            csv_reader = csv.reader(file)
            headers = ['SR NO', 'Branch', 'Enrollment Number', 'NAME', 'Mentor', 'Division', 'Roll No.']
            
            # Add subject total columns
            subject_totals = ['PS Total', 'FSD-1 Total', 'DE Total', 'FCSP-1 Total', 'ETC Total']
            headers.extend(subject_totals)
            
            for row in csv_reader:
                if len(row) > 10:
                    # Create dictionary for each student
                    student_dict = {
                        'SR NO': row[0],
                        'Branch': row[1],
                        'Enrollment Number': row[2],
                        'NAME': row[3],
                        'Mentor': row[4],
                        'Division': row[5], 
                        'Roll No.': row[6]
                    }
                    
                    # Calculate totals for each subject
                    # PS Total (columns 7-10)
                    try:
                        ps_scores = [float(x.strip()) if x.strip() != 'AB' else 0 for x in row[7:11]]
                        student_dict['PS Total'] = min(sum(ps_scores), 100)
                    except (ValueError, IndexError):
                        student_dict['PS Total'] = 0
                    
                    # FSD-1 Total (columns 12-15)
                    try:
                        fsd_scores = [float(x.strip()) if x.strip() != 'AB' else 0 for x in row[12:16]]
                        student_dict['FSD-1 Total'] = min(sum(fsd_scores), 100)
                    except (ValueError, IndexError):
                        student_dict['FSD-1 Total'] = 0
                    
                    # DE Total (columns 17-20)
                    try:
                        de_scores = [float(x.strip()) if x.strip() != 'AB' else 0 for x in row[17:21]]
                        student_dict['DE Total'] = min(sum(de_scores), 100)
                    except (ValueError, IndexError):
                        student_dict['DE Total'] = 0
                    
                    # FCSP-1 Total (columns 22-25)
                    try:
                        fcsp_scores = [float(x.strip()) if x.strip() != 'AB' else 0 for x in row[22:26]]
                        student_dict['FCSP-1 Total'] = min(sum(fcsp_scores), 100)
                    except (ValueError, IndexError):
                        student_dict['FCSP-1 Total'] = 0
                    
                    # ETC Total (columns 27-30)
                    try:
                        etc_scores = [float(x.strip()) if x.strip() != 'AB' else 0 for x in row[27:31]]
                        student_dict['ETC Total'] = min(sum(etc_scores), 100)
                    except (ValueError, IndexError):
                        student_dict['ETC Total'] = 0
                    
                    # Only add non-empty records
                    if student_dict['NAME'] and student_dict['Enrollment Number']:
                        data.append(student_dict)
        
        return data
    except Exception as e:
        st.error(f"Error reading CSV file: {str(e)}")
        return []

def main():
    st.title("Student Performance Analysis")
    
    # Load data
    data = load_data()
    
    if not data:
        st.error("No data available. Please check if the CSV file is present and properly formatted.")
        return
    
    # search functionality
    search_term = st.text_input("Enter Student Name or Enrollment Number")
    
    if search_term:
        filtered_data = [
            student for student in data 
            if search_term.lower() in str(student.get('NAME', '')).lower() or 
               search_term.lower() in str(student.get('Enrollment Number', '')).lower()
        ]
        
        if filtered_data:
            # Display
            display_columns = ['SR NO', 'Branch', 'Enrollment Number', 'NAME', 'Mentor', 'Division', 'Roll No.'] + ['PS Total', 'FSD-1 Total', 'DE Total', 'FCSP-1 Total', 'ETC Total']
            
            # formatted table
            table_data = []
            for student in filtered_data:
                row = {col: student.get(col, '') for col in display_columns}
                table_data.append(row)
            
            st.table(table_data)
            
            # Only show tabs if a student is found
            tab1, tab2, tab3= st.tabs(["Performance Analysis", "Subject Distribution", "Statistics"])
            
            with tab1:
                st.header("Performance Analysis")
                # Show individual student's performance analysis
                if len(filtered_data) == 1:
                    student = filtered_data[0]
                    subjects = {
                        'PS': student.get('PS Total', 0),
                        'FSD-1': student.get('FSD-1 Total', 0),
                        'DE': student.get('DE Total', 0),
                        'FCSP-1': student.get('FCSP-1 Total', 0),
                        'ETC': student.get('ETC Total', 0)
                    }
                    
                    # Create a bar graph using matplotlib and numpy
                    plt.figure(figsize=(10, 5))
                    subject_names = list(subjects.keys())
                    subject_scores = np.array(list(subjects.values()))
                    plt.bar(subject_names, subject_scores, color='blue')
                    plt.ylabel("Score")
                    plt.title(f"Subject-wise Performance for {student.get('NAME', '')}")
                    plt.ylim(0, 100)
                    st.pyplot(plt)
            
            with tab2:
                st.header("Subject Distribution")
                # Show class distribution with student's position marked
                if len(filtered_data) == 1:
                    for subject in ['PS Total', 'FSD-1 Total', 'DE Total', 'FCSP-1 Total', 'ETC Total']:
                        scores = []
                        for s in data:
                            if subject in s and s[subject] != 'AB':
                                try:
                                    score = float(s[subject])
                                    scores.append(score)
                                except ValueError:
                                    continue
                        
                        if scores:
                            plt.figure(figsize=(10, 5))
                            plt.hist(scores, bins=20, alpha=0.7, color='blue', edgecolor='black')
                            
                            # Add student's score as a vertical line
                            student_score = float(filtered_data[0].get(subject, 0))
                            if student_score > 0:
                                plt.axvline(student_score, color='red', linestyle='dashed', linewidth=2,
                                            label="Your Score")
                            
                            plt.title(f"Score Distribution - {subject.replace(' Total', '')}")
                            plt.xlabel("Score")
                            plt.ylabel("Number of Students")
                            plt.legend()
                            st.pyplot(plt)
            
            with tab3:
                st.header("Statistics")
                if len(filtered_data) == 1:
                    student = filtered_data[0]
                    total_students = len(data)
                    
                    # Calculate student's rank in each subject
                    for subject in ['PS Total', 'FSD-1 Total', 'DE Total', 'FCSP-1 Total', 'ETC Total']:
                        valid_scores = []
                        for s in data:
                            if subject in s and s[subject] != 'AB':
                                try:
                                    score = float(s[subject])
                                    valid_scores.append(score)
                                except ValueError:
                                    continue
                        
                        valid_scores.sort(reverse=True)
                        student_score = float(student.get(subject, 0))
                        rank = valid_scores.index(student_score) + 1 if student_score in valid_scores else "N/A"
                        
                        st.write(f"{subject.replace(' Total', '')}: Rank {rank}/{len(valid_scores)}")
        else:
            st.write("No matching students found.")
    else:
        st.write("Please enter a student name or enrollment number to view their performance analysis.")

if __name__ == "__main__":
    main()
