
from flask import Flask, render_template, request
import pymupdf

app = Flask(__name__)

# Skills Database
SKILLS_LIST = [
    "Python",
    "Java",
    "C",
    "C++",
    "OOP",
    "SQL",
    "Machine Learning",
    "Artificial Intelligence",
    "Deep Learning",
    "NLP",
    "Data Science",
    "Data Analytics",
    "Power BI",
    "Excel",
    "HTML",
    "CSS",
    "JavaScript",
    "React.js",
    "Express.js",
    "MongoDB",
    "MySQL",
    "Flask",
    "Django",
    "REST APIs",
    "Git",
    "Communication",
    "Problem-solving",
    "Teamwork",
    "Leadership",
    "Time Management"
]

# Job Roles and Required Skills
JOB_ROLES = {
    "Python Developer": [
        "Python", "SQL", "Flask", "Django", "Git"
    ],
    "Java Developer": [
        "Java", "SQL", "OOP", "Git", "REST APIs"
    ],
    "Data Analyst": [
        "Python", "SQL", "Excel", "Power BI",
        "Data Analytics"
    ],
    "Web Developer": [
        "HTML", "CSS", "JavaScript",
        "React.js", "REST APIs"
    ]
}

# Learning Recommendations
SKILL_RECOMMENDATIONS = {
    "Django": "Learn Django basics and build a simple web application.",
    "Git": "Learn Git commands like add, commit and push.",
    "SQL": "Practice SQL queries, joins and database operations.",
    "Python": "Learn Python basics, functions and OOP concepts.",
    "Flask": "Learn Flask routing and create web applications.",
    "Java": "Learn Java programming and object-oriented concepts.",
    "OOP": "Learn object-oriented programming concepts.",
    "Power BI": "Learn data visualization and create Power BI dashboards.",
    "Excel": "Practice Excel formulas, charts and data analysis.",
    "HTML": "Learn HTML tags and webpage structure.",
    "CSS": "Learn CSS styling and responsive web design.",
    "JavaScript": "Learn JavaScript fundamentals and DOM manipulation.",
    "React.js": "Learn React components, props and state.",
    "REST APIs": "Learn how REST APIs work and how to build them.",
    "Data Analytics": "Practice data cleaning, analysis and visualization."
}


# Extract Skills from Resume
def extract_skills(resume_text):
    extracted_skills = []
    text = resume_text.lower()

    for skill in SKILLS_LIST:
        if skill.lower() in text:
            extracted_skills.append(skill)

    return extracted_skills


# Analyze Skill Gap
def analyze_skill_gap(extracted_skills):
    results = []

    for role, required_skills in JOB_ROLES.items():

        matched_skills = [
            skill for skill in required_skills
            if skill.lower() in
            [s.lower() for s in extracted_skills]
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill.lower() not in
            [s.lower() for s in extracted_skills]
        ]

        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

        recommendations = [
            SKILL_RECOMMENDATIONS.get(
                skill,
                f"Start learning {skill} and practice with small projects."
            )
            for skill in missing_skills
        ]

        results.append({
            "role": role,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_percentage": round(match_percentage, 2),
            "recommendations": recommendations
        })

    return results


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Resume Upload Page
@app.route("/upload")
def upload():
    return render_template("upload.html")


# Resume Analysis
@app.route("/analyze", methods=["POST"])
def analyze():

    if "resume" not in request.files:
        return "Please select a resume!"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected!"

    if not file.filename.lower().endswith(".pdf"):
        return "Please upload a PDF file!"

    try:
        pdf_bytes = file.read()

        document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        resume_text = ""

        for page in document:
            resume_text += page.get_text()

        document.close()

        if not resume_text.strip():
            return "No readable text found in this PDF."

        extracted_skills = extract_skills(resume_text)

        skill_gap_results = analyze_skill_gap(
            extracted_skills
        )

        best_role = max(
            skill_gap_results,
            key=lambda x: x["match_percentage"]
        )

        return render_template(
            "result.html",
            resume_text=resume_text,
            skills=extracted_skills,
            results=skill_gap_results,
            best_role=best_role
        )

    except Exception as e:
        return f"Error reading PDF: {e}"


if __name__ == "__main__":
    app.run(debug=True)
