"""
Part 5: Mini Project - Personal Website with Flask
===================================================
A complete personal website using everything learned in Parts 1-4.

How to Run:
1. Make sure venv is activated
2. Run: python app.py
3. Open browser: http://localhost:5000
"""


# =============================================================================
# PROJECT STRUCTURE:
# =============================================================================
#
# part-5/
# ├── app.py              <- You are here
# ├── static/
# │   └── style.css       <- CSS styles
# └── templates/
#     ├── base.html       <- Base template (inherited by all pages)
#     ├── index.html      <- Home page
#     ├── about.html      <- About page
#     ├── projects.html   <- Projects list
#     ├── project_detail.html <- Single project view
#     └── contact.html    <- Contact page
#
# =============================================================================

# =============================================================================
# EXERCISES:
# =============================================================================
#
# Exercise 5.1: Personalize your website
#   - Update PERSONAL_INFO with your real information
#   - Add your actual skills and projects
#
# Exercise 5.2: Add a new page
#   - Create a /blog route
#   - Add blog posts data structure
#   - Create blog.html template
#
# Exercise 5.3: Enhance the styling
#   - Modify static/style.css
#   - Add your own color scheme
#   - Make it responsive for mobile
#
# Exercise 5.4: Add more dynamic features
#   - Create a /skill/<skill_name> route
#   - Show projects that use that skill
#
# =============================================================================

from flask import Flask, render_template

app = Flask(__name__)

# =========================
# Exercise 5.1: Personal Info
# =========================
PERSONAL_INFO = {
    "name": "Komal Satalkar",
    "title": "Frontend & Python Flask Developer",
    "bio": "Passionate frontend developer with experience in Flask and web development.",
    "about": "I am a Frontend & Python Flask Developer.",
    "email": "komal@example.com",
    "phone": "9999999999",
    "github": "https://github.com/yourusername",
    "linkedin": "https://linkedin.com/in/yourusername",
    "skills": ["HTML", "CSS", "JavaScript", "Python", "Flask"],
    "projects": [
        {
            "id": 1,
            "name": "Ride PMPML",
            "description": "Online Bus Ticket System",
            "skills": ["HTML", "CSS", "Python", "Flask"]
        },
        {
            "id": 2,
            "name": "Portfolio Website",
            "description": "Personal Portfolio using Flask",
            "skills": ["HTML", "CSS", "Flask"]
        }
    ]
}

# =========================
# Blog Data (Exercise 5.2)
# =========================
BLOG_POSTS = [
    {
        "title": "Learning Flask",
        "content": "Flask is a lightweight Python web framework.",
        "date": "2026-01-07"
    },
    {
        "title": "Why Web Development",
        "content": "Web development is creative and powerful.",
        "date": "2026-01-05"
    }
]

# =========================
# Projects dataset (used by templates)
# =========================
PROJECTS = [
    {
        "id": 1,
        "name": "Personal Website",
        "description": "A Flask-powered personal portfolio website.",
        "tech": ["Python", "Flask", "HTML", "CSS"],
        "skills": ["Python", "Flask", "HTML", "CSS"],
        "status": "In Progress",
    },
    {
        "id": 2,
        "name": "Todo App",
        "description": "A simple task management application.",
        "tech": ["Python", "Flask", "SQLite"],
        "skills": ["Python", "Flask", "SQLite"],
        "status": "Planned",
    },
    {
        "id": 3,
        "name": "Translator Dashboard",
        "description": "Display translation data from an API.",
        "tech": ["Python", "Flask", "API"],
        "skills": ["Python", "Flask", "API"],
        "status": "Completed",
    },
]

# =========================
# Routes
# =========================

@app.route("/")
def index():
    # pass the latest blog post (if any) so templates referencing `post` work
    post = BLOG_POSTS[0] if BLOG_POSTS else {}
    return render_template("index.html", info=PERSONAL_INFO, post=post)

# Add alias endpoint 'home' so templates using url_for('home') work
app.add_url_rule('/', endpoint='home', view_func=index)

@app.route("/about")
def about():
    return render_template("about.html", info=PERSONAL_INFO)

@app.route("/projects")
def projects():
    return render_template("projects.html", info=PERSONAL_INFO, projects=PROJECTS)

@app.route("/project/<int:project_id>")
def project_detail(project_id):
    project = next((p for p in PROJECTS if p["id"] == project_id), None)
    return render_template("project_detail.html", info=PERSONAL_INFO, project=project, project_id=project_id)

@app.route("/contact")
def contact():
    return render_template("contact.html", info=PERSONAL_INFO)

# =========================
# Exercise 5.2: Blog Page
# =========================
@app.route("/blog")
def blog():
    return render_template("blog.html", info=PERSONAL_INFO, posts=BLOG_POSTS)

# =========================
# Exercise 5.4: Skill Filter
# =========================
@app.route("/skill/<skill_name>")
def skill(skill_name):
    filtered_projects = [
        p for p in PROJECTS
        if skill_name in p.get("skills", []) or skill_name in p.get("tech", [])
    ]
    return render_template("projects.html", info=PERSONAL_INFO, projects=filtered_projects)

# =========================
if __name__ == "__main__":
    app.run(debug=True)
