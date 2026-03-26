from flask import Flask, render_template, request, redirect
from db_config import get_connection
from ai_matcher import analyze_match
import requests

app = Flask(__name__)

# Home page → Student registration
@app.route('/')
def index():
    return render_template('index.html')


# Register student
@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    email = request.form['email']
    skills = request.form['skills']
    interests = request.form['interests']
    password = request.form['password']

    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
    "INSERT INTO Students (name,email,skills,interests,password) VALUES (?, ?, ?, ?, ?)",
    (name, email, skills, interests, password)
)
            conn.commit()
    except Exception as e:
        return f"Error inserting student: {e}"

    return redirect(f'/dashboard?email={email}')


# Dashboard → show recommendations
@app.route('/dashboard')
def dashboard():
    email = request.args.get('email')
    query = request.args.get('query', '').lower()

    with get_connection() as conn:
        cursor = conn.cursor()

        # Get student data
        cursor.execute("SELECT student_id, skills FROM Students WHERE email=?", (email,))
        student = cursor.fetchone()

        if not student:
            return "Student not found!"

        student_id, student_skills = student

        # Safety check
        if not student_skills:
            student_skills = ""

        # Fetch opportunities
        cursor.execute("SELECT title, type, skills_req FROM Opportunities")
        opportunities = cursor.fetchall()

    # Categories
    internships = []
    projects = []
    courses = []

    for title, type_, opp_skills in opportunities:
        result = analyze_match(student_skills, opp_skills)

    item = {
        'title': title,
        'score': result['score'],
        'matched': result['matched'],
        'missing': result['missing']
    }

    t = type_.strip().lower()

    if t == 'internship' or t == 'job':
        internships.append(item)
    elif t == 'project':
        projects.append(item)
    elif t == 'course':
        courses.append(item)

        # Categorization
        if type_.lower() in ['internship', 'job']:
            internships.append(item)
        elif type_.lower() == 'project':
            projects.append(item)
        elif type_.lower() == 'course':
            courses.append(item)

    # Sort each category
    internships.sort(key=lambda x: x['score'], reverse=True)
    projects.sort(key=lambda x: x['score'], reverse=True)
    courses.sort(key=lambda x: x['score'], reverse=True)

    return render_template(
        'dashboard.html',
        internships=internships,
        projects=projects,
        courses=courses,
        email=email,
        query=query
    )
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM Students WHERE email=? AND password=?",
                (email, password)
            )
            user = cursor.fetchone()

        if user:
            return redirect(f'/dashboard?email={email}')
        else:
            return "Invalid credentials"

    return render_template('login.html')
@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.form['message'].lower()

    if "python" in user_msg:
        reply = "Focus on Python projects and internships."
    elif "sql" in user_msg:
        reply = "SQL is great for database roles."
    else:
        reply = "Try improving your skills and exploring opportunities."

    return {"reply": reply}


def initialize_data():
    from db_config import get_connection

    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM Opportunities")
        count = cursor.fetchone()[0]

        if count == 0:
            print("Adding default opportunities...")
            # call your insert logic here
if __name__ == '__main__':
    initialize_data()
    app.run(debug=True)