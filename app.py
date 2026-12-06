# Read the existing Streamlit application

with open("app.py", "r") as file:
    code = file.read()

# Add animated CSS

css_code = '''
st.markdown("""
<style>

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes gradientMove {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-8px); }
}

h1 {
    animation: fadeIn 1s ease-out;
}

h2, h3 {
    animation: fadeIn 1.2s ease-out;
}

.stApp {
    animation: fadeIn 0.8s ease-out;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #172554, #312e81, #4338ca
    );
    background-size: 200% 200%;
    animation: gradientMove 6s ease infinite;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #6366f1;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-7px);
    box-shadow: 0 10px 25px rgba(99,102,241,0.35);
}

.stButton button {
    border-radius: 10px;
    transition: all 0.3s ease;
}

.stButton button:hover {
    transform: translateY(-3px);
    box-shadow: 0 5px 15px rgba(99,102,241,0.35);
}

.duca-hero {
    background: linear-gradient(
        120deg, #0f172a, #312e81, #4f46e5, #0f172a
    );
    background-size: 300% 300%;
    animation: gradientMove 8s ease infinite,
               fadeIn 1.2s ease-out;
    padding: 35px;
    border-radius: 18px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
    border: 1px solid #818cf8;
}

.duca-hero h2 {
    color: white;
    font-size: 32px;
    animation: float 4s ease-in-out infinite;
}

.duca-hero p {
    color: #e0e7ff;
    font-size: 16px;
}

[data-testid="stSidebar"] {
    border-right: 1px solid #6366f1;
}

</style>
""", unsafe_allow_html=True)
'''

marker = '    layout="wide"\n)\n'

hero_marker = 'st.subheader("Dynamic University Classroom Allocation Agent")'

hero_code = '''
st.markdown("""
<div class="duca-hero">
    <h2>Welcome to DUCA AI</h2>
    <p>Intelligent Classroom Allocation System</p>
    <p>Smart Scheduling | AI Search | Optimization</p>
</div>
""", unsafe_allow_html=True)
'''

if marker in code and hero_marker in code:

    code = code.replace(
        marker,
        marker + "\n" + css_code,
        1
    )

    code = code.replace(
        hero_marker,
        hero_marker + "\n\n" + hero_code,
        1
    )

    with open("app.py", "w") as file:
        file.write(code)

    print("DUCA animation design added successfully!")

else:
    print("Required code section not found. Please check app.py.")
