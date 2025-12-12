import streamlit as st

# Set page config at the top
st.set_page_config(page_title="Student Performance and Attendance Analysis", layout="wide")

def main():
    st.title("Student Performance and Attendance Analysis")

    st.sidebar.header("Student Performance Tracker")
    app_mode = st.sidebar.selectbox("Choose the mode", ["Performance Analysis", "Attendance Analysis"])

    if app_mode == "Performance Analysis":
        st.subheader("Performance Analysis")
        # Run n1.py
        import n1 
        n1.main()  # Call n1.py

    elif app_mode == "Attendance Analysis":
        st.subheader("Attendance Analysis")
        # Run n2.py 
        import n2 
        n2.main()  # Call n2.py

if __name__ == "__main__":
    main() 