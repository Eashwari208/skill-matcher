from db_config import get_connection

opportunities = [
    
    # Internships / Jobs
    ('Python Developer Internship', 'Internship', 'Python,SQL', 'Work on backend systems'),
    
    # Projects
    ('Build ML Model Project', 'Project', 'Python,Machine Learning', 'Hands-on ML project'),

    # Learning Resources
    ('Learn Python Course', 'Course', 'Python', 'Beginner to advanced Python course'),
    ('SQL Mastery Course', 'Course', 'SQL', 'Learn SQL from scratch'),  # ✅ FIXED (comma added)

    # Opportunities
    ('Machine Learning Project', 'Project', 'Python,Pandas,NumPy', 'Work on ML datasets'),
    ('Frontend Internship', 'Internship', 'HTML,CSS,JavaScript', 'Create modern UI designs'),
    ('Database Admin', 'Job', 'SQL,Python', 'Manage company databases')
]

with get_connection() as conn:
    cursor = conn.cursor()
    for title, type_, skills_req, desc in opportunities:
        cursor.execute(
            "INSERT INTO Opportunities (title,type,skills_req,description) VALUES (?, ?, ?, ?)",
            (title, type_, skills_req, desc)
        )
    conn.commit()

print("Additional opportunities added!")