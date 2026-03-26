def analyze_match(student_skills, opp_skills):
    student_set = set([s.strip().lower() for s in student_skills.split(',') if s.strip()])
    opp_set = set([s.strip().lower() for s in opp_skills.split(',') if s.strip()])

    matched = student_set & opp_set
    missing = opp_set - student_set

    if len(opp_set) == 0:
        score = 0
    else:
        score = len(matched) / len(opp_set) * 100

    return {
        "score": round(score, 2),
        "matched": list(matched),
        "missing": list(missing)
    }