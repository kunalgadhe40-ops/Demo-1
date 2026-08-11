import streamlit as st
import mysql.connector
def connection():
    con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="attendance"
    )
    return con
def add_student(name, roll):
    con = connection()
    cur = con.cursor()

    query = """
        INSERT INTO students(name, roll)
        VALUES (%s, %s)
    """

    cur.execute(query, (name, roll))
    con.commit()
    con.close()
    
st.title("Student Registration Form")

st.text_input("student name:")

st.date_input("date of birth")
st.selectbox("Gender:",["Male","Female","Other"])

st.selectbox("Choose your academic year",["first year","second year","third year","final year"])

st.selectbox("Couse/Dapartment",["B.Sc","BCA","B.Tech"])

st.text_input("College/School name:")

st.text_input("Email:")

st.text_input("Mobile number:")

st.text_input("Address")

kunal = st.button("Registration",key="Registration")

st.success("Registraton in successfully complete")

