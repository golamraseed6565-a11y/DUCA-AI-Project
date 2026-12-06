
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="DUCA - Classroom Allocation",
    page_icon="🏫",
    layout="wide"
)

classrooms = {
    "Room": ["R101", "R102", "R103", "R201", "R202", "LAB1"],
    "Capacity": [40, 50, 35, 60, 45, 30],
    "Type": [
        "Classroom", "Classroom", "Classroom",
        "Classroom", "Classroom", "Computer Lab"
    ],
    "Projector": [True, True, False, True, False, True],
    "Computers": [False, False, False, False, False, True],
    "Distance": [100, 150, 200, 250, 180, 120]
}

classroom_df = pd.DataFrame(classrooms)

st.title("🏫 DUCA")
st.subheader("Dynamic University Classroom Allocation Agent")

st.write(
    "An AI-based system for intelligent university classroom management."
)

st.divider()

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Classroom Management",
        "Timetable",
        "AI Room Allocation",
        "Analytics"
    ]
)

if menu == "Dashboard":

    st.header("Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Classrooms", len(classroom_df))
    col2.metric("Total Capacity", classroom_df["Capacity"].sum())
    col3.metric("Computer Labs", 1)

    st.subheader("Classroom Overview")

    st.dataframe(
        classroom_df,
        use_container_width=True
    )

    fig = px.bar(
        classroom_df,
        x="Room",
        y="Capacity",
        color="Type",
        title="Classroom Capacity"
    )

    st.plotly_chart(fig, use_container_width=True)

elif menu == "Classroom Management":

    st.header("Classroom Management")

    st.dataframe(
        classroom_df,
        use_container_width=True
    )

elif menu == "Timetable":

    st.header("University Timetable")

    st.info("Timetable management will be added in the next development step.")

elif menu == "AI Room Allocation":

    st.header("AI Classroom Allocation")

    students = st.number_input(
        "Number of Students",
        min_value=1,
        max_value=200,
        value=30
    )

    needs_projector = st.checkbox("Projector Required")

    needs_computers = st.checkbox("Computers Required")

    if st.button("Find Suitable Classrooms"):

        suitable = classroom_df[
            classroom_df["Capacity"] >= students
        ]

        if needs_projector:
            suitable = suitable[
                suitable["Projector"] == True
            ]

        if needs_computers:
            suitable = suitable[
                suitable["Computers"] == True
            ]

        if suitable.empty:
            st.warning("No suitable classroom found.")

        else:
            st.success("Suitable classrooms found!")
            st.dataframe(suitable, use_container_width=True)

elif menu == "Analytics":

    st.header("Classroom Analytics")

    fig = px.pie(
        classroom_df,
        names="Type",
        title="Classroom Types"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.caption("DUCA | AI-Based Classroom Allocation System")
