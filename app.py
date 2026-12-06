
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="DUCA AI",
    page_icon="🏫",
    layout="wide"
)

st.markdown("""
<style>
@keyframes gradientMove {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
@keyframes fadeIn {
    from {opacity: 0; transform: translateY(20px);}
    to {opacity: 1; transform: translateY(0);}
}
.duca-hero {
    background: linear-gradient(120deg,#0f172a,#312e81,#4f46e5);
    background-size: 300% 300%;
    animation: gradientMove 8s ease infinite, fadeIn 1s ease;
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}
.duca-hero h1 {
    color: white;
    font-size: 38px;
}
.duca-hero p {
    color: #e0e7ff;
    font-size: 17px;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg,#172554,#312e81);
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #6366f1;
    transition: 0.3s;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
}
.stButton button {
    border-radius: 10px;
    transition: 0.3s;
}
.stButton button:hover {
    transform: translateY(-3px);
}
</style>
""", unsafe_allow_html=True)

rooms = pd.DataFrame({
    "Room": ["R101", "R102", "R103", "R201", "R202", "LAB1"],
    "Capacity": [40, 50, 35, 60, 45, 30],
    "Type": ["Classroom", "Classroom", "Classroom",
             "Classroom", "Classroom", "Computer Lab"],
    "Projector": ["Yes", "Yes", "No", "Yes", "No", "Yes"],
    "Computers": ["No", "No", "No", "No", "No", "Yes"],
    "Distance": [100, 150, 200, 250, 180, 120]
})

timetable = pd.DataFrame({
    "Course": ["Artificial Intelligence", "Data Structures",
               "Programming Lab", "Database Systems"],
    "Teacher": ["Mr Ahmed", "Ms Sara", "Mr Ali", "Ms Hina"],
    "Day": ["Monday", "Monday", "Monday", "Tuesday"],
    "Time": ["09:00-10:00", "10:00-11:00",
             "09:00-11:00", "11:00-12:00"],
    "Room": ["R101", "R102", "LAB1", "R201"],
    "Students": [35, 45, 25, 55]
})

st.markdown("""
<div class="duca-hero">
<h1>🏫 Welcome to DUCA AI</h1>
<p>Dynamic University Classroom Allocation Agent</p>
<p>Smart Scheduling | AI Search | Classroom Optimization</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("DUCA AI")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Classroom Management",
     "Timetable", "AI Room Allocation", "Analytics"]
)

if page == "Dashboard":
    st.title("📊 Dashboard Overview")
    a, b, c = st.columns(3)
    a.metric("Total Classrooms", len(rooms))
    b.metric("Total Capacity", int(rooms["Capacity"].sum()))
    c.metric("Scheduled Classes", len(timetable))

    st.subheader("Classroom Capacity")
    fig = px.bar(
        rooms, x="Room", y="Capacity",
        color="Capacity", text="Capacity",
        title="Capacity of Available Rooms"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recent Timetable")
    st.dataframe(timetable, use_container_width=True)

elif page == "Classroom Management":
    st.title("🏫 Classroom Management")
    st.dataframe(rooms, use_container_width=True)

elif page == "Timetable":
    st.title("📅 University Timetable")
    st.dataframe(timetable, use_container_width=True)

elif page == "AI Room Allocation":
    st.title("🤖 AI Room Allocation")
    st.write("Select course requirements to find a suitable classroom.")

    students = st.number_input(
        "Number of Students", min_value=1, max_value=100, value=35
    )
    projector = st.checkbox("Projector Required")
    computers = st.checkbox("Computers Required")

    if st.button("Find Best Classroom"):
        available = rooms[rooms["Capacity"] >= students].copy()

        if projector:
            available = available[available["Projector"] == "Yes"]

        if computers:
            available = available[available["Computers"] == "Yes"]

        if len(available) > 0:
            available = available.sort_values(
                by="Distance", ascending=True
            )
            st.success("Suitable classrooms found!")
            st.dataframe(available, use_container_width=True)
        else:
            st.warning("No suitable classroom found.")

elif page == "Analytics":
    st.title("📈 Classroom Analytics")

    fig = px.pie(
        rooms,
        names="Type",
        title="Classroom Types Distribution",
        hole=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.bar(
        rooms,
        x="Room",
        y="Distance",
        title="Distance of Classrooms"
    )
    st.plotly_chart(fig2, use_container_width=True)

st.divider()
st.caption("DUCA AI | Intelligent Classroom Allocation System")
