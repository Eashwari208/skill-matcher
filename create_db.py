import sqlite3

# Connect to database
conn = sqlite3.connect('skill_matcher.db')
cursor = conn.cursor()

# Create Students table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    skills TEXT,
    interests TEXT,
    password TEXT
)
''')

# Create Opportunities table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Opportunities (
    opp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    type TEXT,
    skills_req TEXT,
    description TEXT
)
''')

# Create Matches table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Matches (
    match_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    opp_id INTEGER,
    score REAL,
    FOREIGN KEY(student_id) REFERENCES Students(student_id),
    FOREIGN KEY(opp_id) REFERENCES Opportunities(opp_id)
)
''')

# ❗ Clear old data (IMPORTANT)
cursor.execute("DELETE FROM Opportunities")

# Insert improved data (multi-type)
cursor.execute('''
INSERT INTO Opportunities (title, type, skills_req, description)
VALUES
-- Internships
('Python Web Development Internship', 'Internship', 'Python,HTML,SQL', 'Build web apps'),
('Frontend Developer Internship', 'Internship', 'HTML,CSS,JS', 'Design UI'),

-- Projects
('Data Analysis Project', 'Project', 'Python,SQL,Pandas', 'Analyze datasets'),
('Machine Learning Project', 'Project', 'Python,NumPy,Pandas', 'Build ML models'),

-- Courses
('Learn Python Course', 'Course', 'Python', 'Beginner to advanced Python'),
('SQL Mastery Course', 'Course', 'SQL', 'Learn SQL from scratch')
''')

# Save & close
conn.commit()
conn.close()

print("Database reset and updated successfully!")