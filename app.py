import os
from pathlib import Path
from flask import Flask, flash, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent
MESSAGE_FILE = BASE_DIR / "messages" / "messages.txt"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "development-only-change-this-before-deployment"
)

# Keep personal details and project information in one place.
# Verify the email address before publishing: the original project used "gamil.com".
student = {
    "name": "Leul Eyasu",
    "role": "Python Developer",
    "tagline": "I build practical applications and enjoy understanding how technology works.",
    "bio": (
        "I am a university student and Python developer interested in building useful "
        "software, learning web development, and exploring how technology works. "
        "I enjoy turning ideas into projects and improving my skills through practice."
    ),
    "skills": ["Python", "Flask", "Tkinter", "Git", "HTML", "CSS", "Bootstrap", "JSON"],
    "email": "leulleul334@gamil.com",  # Check this address before publishing.
    "github": "https://github.com/Leul-Eyasu",
    "projects": [
        {
            "number": "01",
            "title": "Smart Library Management System",
            "description": (
                "A library application with console and graphical interfaces. "
                "It supports book and user management, searching, borrowing and returning, "
                "with data stored in JSON files."
            ),
            "tech": ["Python", "OOP", "JSON", "Tkinter"],
            "github": "https://github.com/Leul-Eyasu/Smart_Library_System",
            "type": "Desktop application",
        },
        {
            "number": "02",
            "title": "Personal Portfolio",
            "description": (
                "A Flask-powered website that presents my background, skills, projects "
                "and learning interests, with a contact form for visitors."
            ),
            "tech": ["Python", "Flask", "HTML", "CSS", "Bootstrap"],
            "github": "https://github.com/Leul-Eyasu/Personal-Portfolio",
            "type": "Web application",
        },
        {
            "number": "03",
            "title": "Higa Model Boarding School Website",
            "description": "A group project building a school website with student registration, contact forms, events, and an admin dashboard.",
            "tech": ["Python", "Flask", "HTML", "CSS", "JavaScript", "SQLite"],
            "github": "https://github.com/Leul-Eyasu/School-Website",
            "type": "Web application",
        },
    ],
    "learning": [
        {
            "title": "Web development",
            "description": "Building and improving web applications with Python and Flask.",
        },
        {
            "title": "Databases",
            "description": "Learning how applications store, organize and retrieve data.",
        },
        {
            "title": "APIs and live data",
            "description": "Understanding how applications communicate with external services.",
        },
        {
            "title": "Application development",
            "description": "Practising CRUD operations, interfaces and maintainable code.",
        },
    ],
}


@app.context_processor
def inject_globals():
    return {"current_year": __import__("datetime").date.today().year}


@app.route("/")
def home():
    return render_template("index.html", student=student, page="home")


@app.route("/projects")
def projects():
    return render_template("projects.html", student=student, page="projects")


@app.route("/learning")
def learning():
    return render_template("learning.html", student=student, page="learning")


@app.route("/contact")
def contact():
    return render_template("contact.html", student=student, page="contact")


@app.route("/contact/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not message:
        flash("Please enter both your name and a message.", "error")
        return redirect(url_for("contact"))

    if len(name) > 80:
        flash("Please keep your name under 80 characters.", "error")
        return redirect(url_for("contact"))

    if len(message) > 2000:
        flash("Please keep your message under 2,000 characters.", "error")
        return redirect(url_for("contact"))

    # Store each submission on its own line. JSON encoding keeps special
    # characters and line breaks from corrupting the message file.
    import json
    MESSAGE_FILE.parent.mkdir(parents=True, exist_ok=True)
    record = {"name": name, "message": message}
    with MESSAGE_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

    flash("Thanks for reaching out. Your message has been received.", "success")
    return redirect(url_for("contact"))


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html", student=student, page=""), 404


if __name__ == "__main__":
    # Debug mode is useful locally. Turn it off before deploying publicly.
    app.run(debug=True)
