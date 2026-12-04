# Personal Portfolio — Improved Version

A responsive personal portfolio built with Python, Flask, Jinja templates, HTML, CSS and Bootstrap.

## Features

- Responsive navigation and page layouts
- Home page with introduction, skills and featured projects
- Projects page with descriptions, technologies and GitHub links
- Learning page
- Contact form with server-side validation
- Contact submissions saved locally in `messages/messages.txt`
- Custom 404 page

## Requirements

- Python 3.10 or newer
- pip
- Internet connection for Bootstrap, Bootstrap Icons and Google Fonts CDNs

## Run on Linux Mint

Open a terminal in this project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Open Firefox and visit:

```text
http://127.0.0.1:5000
```

Stop the server with `Ctrl + C`. Leave the virtual environment with:

```bash
deactivate
```

## Before publishing

1. Open `app.py` and verify the email address in the `student` dictionary. The original project contained `gamil.com`, which may be a typo.
2. Replace or update the bio and skills so they accurately reflect your current experience.
3. The contact form currently saves messages to a local text file. This is suitable for a small local demonstration, not a production contact service.
4. Set a strong `SECRET_KEY` environment variable before deployment. The fallback key in `app.py` is for local development only.
5. Turn off Flask debug mode when deploying publicly.
6. Do not commit real contact messages or secrets to a public Git repository.

## Project structure

```text
Personal_Portfolio_Improved/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── messages/
│   └── messages.txt
├── static/
│   └── style.css
└── templates/
    ├── base.html
    ├── index.html
    ├── projects.html
    ├── learning.html
    ├── contact.html
    └── 404.html
```

## Main Flask routes

- `/` — Home
- `/projects` — Projects
- `/learning` — Learning
- `/contact` — Contact form
- `/contact/submit` — Processes contact form submissions (POST)

## Notes about the design

The original portfolio's Flask structure and project data have been retained and expanded. The updated interface uses a dark developer-focused theme with a restrained blue accent, responsive layouts and reusable Jinja templates.
