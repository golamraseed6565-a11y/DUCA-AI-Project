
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

.stApp {
    background-color: #F4F8FF;
    color: #172554;
}

h1, h2, h3 {
    color: #173B70 !important;
}

@keyframes gradientMove {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

@keyframes float {
    0%, 100% {transform: translateY(0);}
    50% {transform: translateY(-8px);}
}

.duca-banner {
    background: linear-gradient(
        120deg, #123B78, #2563EB, #06B6D4
    );
    background-size: 250% 250%;
    animation: gradientMove 8s ease infinite;
    padding: 35px;
    border-radius: 20px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}

.duca-banner h1 {
    color: white !important;
    animation: float 3s ease-in-out infinite;
}

.duca-banner p {
    color: white;
    font-size: 17px;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #DBEAFE;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 4px 14px rgba(30,64,175,0.08);
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    transition: 0.3s;
}

.stButton button:hover {
    background-color: #1D4ED8;
    transform: translateY(-3px);
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="duca-banner">
    <h1>🏫 DUCA AI</h1>
    <p>Dynamic University Classroom Allocation Agent</p>
    <p>Smart Scheduling | Intelligent Allocation | Optimization</p>
</div>
""", unsafe_allow_html=True)

st.title("Welcome to Smart Campus")
st.write("Your intelligent university classroom management system.")

st.success("DUCA AI interface is ready!")


# Classroom Information

rooms = [
    {"name": "R101", "capacity": 40, "type": "Classroom", "icon": "🏫"},
    {"name": "R102", "capacity": 50, "type": "Classroom", "icon": "🏫"},
    {"name": "R103", "capacity": 35, "type": "Classroom", "icon": "🏫"},
    {"name": "R201", "capacity": 60, "type": "Classroom", "icon": "🏫"},
    {"name": "R202", "capacity": 45, "type": "Classroom", "icon": "🏫"},
    {"name": "LAB1", "capacity": 30, "type": "Computer Lab", "icon": "💻"}
]

st.markdown("""
<style>
.room-card {
    background: white;
    border: 1px solid #bfdbfe;
    border-radius: 18px;
    padding: 18px;
    margin-bottom: 18px;
    box-shadow: 0 5px 18px rgba(30,64,175,0.10);
    transition: 0.35s ease;
    animation: roomAppear 1s ease;
}

@keyframes roomAppear {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.room-card:hover {
    transform: translateY(-8px);
    box-shadow: 0 12px 25px rgba(37,99,235,0.20);
}

.room-scene {
    background: #e0f2fe;
    border-radius: 12px;
    padding: 15px;
    text-align: center;
    margin: 12px 0;
}

.room-board {
    background: #166534;
    color: white;
    padding: 9px;
    border-radius: 6px;
    margin: auto;
    width: 65%;
    font-weight: bold;
}

.room-desks {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin-top: 25px;
}

.room-desk {
    background: #b77945;
    width: 38px;
    height: 19px;
    border-radius: 5px;
    animation: float 3s ease-in-out infinite;
}

.room-desk:nth-child(2) {
    animation-delay: 0.5s;
}

.room-desk:nth-child(3) {
    animation-delay: 1s;
}
</style>
""", unsafe_allow_html=True)

st.divider()
st.title("🏫 Explore University Classrooms")
st.write("Explore the available classrooms in our smart campus.")

columns = st.columns(3)

for i, room in enumerate(rooms):
    with columns[i % 3]:
        st.markdown(f"""
        <div class="room-card">
            <h3>{room['icon']} {room['name']}</h3>
            <div class="room-scene">
                <div class="room-board">SMART BOARD</div>
                <div class="room-desks">
                    <div class="room-desk"></div>
                    <div class="room-desk"></div>
                    <div class="room-desk"></div>
                </div>
                <p>University Classroom</p>
            </div>
            <b>Capacity:</b> {room['capacity']} Students<br>
            <b>Room Type:</b> {room['type']}
        </div>
        """, unsafe_allow_html=True)


# Smart Classroom Allocation

st.divider()
st.title("🤖 Smart Classroom Allocation")
st.write("Find a suitable classroom according to your requirements.")

student_count = st.number_input(
    "Enter Number of Students",
    min_value=1,
    max_value=100,
    value=35
)

room_type = st.selectbox(
    "Select Classroom Type",
    ["Any", "Classroom", "Computer Lab"]
)

if st.button("Find Suitable Classroom"):

    available_rooms = [
        room for room in rooms
        if room["capacity"] >= student_count
        and (room_type == "Any" or room["type"] == room_type)
    ]

    available_rooms.sort(key=lambda room: room["capacity"])

    if available_rooms:
        st.success("Suitable classrooms found!")

        result_columns = st.columns(3)

        for i, room in enumerate(available_rooms):
            with result_columns[i % 3]:
                st.markdown(f"""
                <div class="room-card">
                    <h3>🏫 {room['name']}</h3>
                    <h2>{room['capacity']} Seats</h2>
                    <p>{room['type']}</p>
                    <p>Suitable for your class</p>
                </div>
                """, unsafe_allow_html=True)

    else:
        st.warning("No suitable classroom found.")


# University Timetable

timetable = pd.DataFrame({
    "Course": [
        "Artificial Intelligence",
        "Data Structures",
        "Programming Lab",
        "Database Systems",
        "Probability and Statistics"
    ],
    "Teacher": [
        "Mr Ahmed",
        "Ms Sara",
        "Mr Ali",
        "Ms Hina",
        "Mr Usman"
    ],
    "Day": [
        "Monday",
        "Monday",
        "Monday",
        "Tuesday",
        "Tuesday"
    ],
    "Time": [
        "09:00 - 10:00",
        "10:00 - 11:00",
        "09:00 - 11:00",
        "11:00 - 12:00",
        "12:00 - 01:00"
    ],
    "Room": [
        "R101",
        "R102",
        "LAB1",
        "R201",
        "R202"
    ],
    "Students": [35, 45, 25, 55, 40]
})

st.divider()
st.title("📅 University Class Timetable")
st.write("View scheduled university classes and classroom assignments.")

selected_day = st.selectbox(
    "Select Day",
    ["All Days", "Monday", "Tuesday"]
)

if selected_day == "All Days":
    display_timetable = timetable
else:
    display_timetable = timetable[
        timetable["Day"] == selected_day
    ]

st.dataframe(
    display_timetable,
    use_container_width=True,
    hide_index=True
)

st.metric(
    "Total Scheduled Classes",
    len(display_timetable)
)


# Interactive Analytics Dashboard

st.divider()
st.title("📊 DUCA AI Analytics")
st.write("Visual analysis of university classroom resources.")

rooms_df = pd.DataFrame(rooms)

st.subheader("Classroom Capacity Analysis")

capacity_chart = px.bar(
    rooms_df,
    x="name",
    y="capacity",
    color="capacity",
    text="capacity",
    title="Student Capacity of Each Classroom",
    color_continuous_scale="Blues",
    labels={
        "name": "Classroom",
        "capacity": "Student Capacity"
    }
)

capacity_chart.update_layout(
    plot_bgcolor="white",
    paper_bgcolor="white",
    font_color="#173B70"
)

st.plotly_chart(
    capacity_chart,
    use_container_width=True
)

st.subheader("Classroom Type Distribution")

type_chart = px.pie(
    rooms_df,
    names="type",
    title="Classrooms and Computer Labs",
    hole=0.45,
    color_discrete_sequence=["#2563EB", "#06B6D4"]
)

st.plotly_chart(
    type_chart,
    use_container_width=True
)

st.subheader("Campus Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Rooms", len(rooms_df))
col2.metric("Total Seats", int(rooms_df["capacity"].sum()))
col3.metric("Average Capacity", round(rooms_df["capacity"].mean(), 1))
