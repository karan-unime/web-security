WEB SECURITY LAB

PROJECT DESCRIPTION

This project is a Flask-based web application that demonstrates common web security vulnerabilities and their defenses based on the OWASP Top 10.

It is designed for students and beginners to understand:

How attacks work
Why applications become vulnerable
How to protect applications
This project is for educational purposes only.

VULNERABILITIES DEMONSTRATED

SQL Injection – Login page
Stored Cross-Site Scripting (XSS) – Blog comments
Cross-Site Request Forgery (CSRF) – Settings page
Broken Access Control – Admin panel
Sensitive Data Exposure – Plaintext passwords

TECHNOLOGIES USED

Python
Flask Framework
SQLite Database
HTML / Jinja2
CSS

PROJECT FILES

app.py
users.db
templates folder

Templates:

login.html
dashboard.html
blog.html
settings.html
admin.html
attacker.html

README.txt

SYSTEM REQUIREMENTS

Any PC with:

Windows / Linux / Mac
Python 3 installed
Internet connection for Flask installation

HOW TO SET UP ON ANY PC

STEP 1 – Install Python

Go to:
https://www.python.org

Download Python 3

During installation:
✔ Tick “Add Python to PATH”
✔ Click Install

Verify installation:

Open CMD or Terminal and type:
python --version

STEP 2 – Install Flask

Open CMD or Terminal:
pip install flask

STEP 3 – Download Project

Option 1: Download ZIP from GitHub
Option 2: Clone using Git

STEP 4 – Run the Application

Open CMD inside project folder.

Type:
python app.py

STEP 5 – Open in Browser

Open browser and go to:
http://127.0.0.1:5000

DEFAULT LOGIN DETAILS

Username: admin
Password: admin123

HOW TO PERFORM ATTACK DEMOS

SQL INJECTION
Try entering wrong credentials and test query handling.

XSS
Post script tags in blog comments and observe behavior.

CSRF
Open attacker.html while logged in and see email change attempt.

ADMIN ACCESS
Any logged-in user can open /admin.

DEFENSE MECHANISMS

SQL Injection protected using parameterized queries.
XSS protected using Jinja auto-escaping.
CSRF protected using token validation.

LEARNING OUTCOMES

After using this project, you will understand:

How SQL injection works
How XSS attacks happen
Why CSRF is dangerous
Why access control is important
How to write secure Flask code

IMPORTANT WARNING

This project contains intentionally vulnerable code for learning.
DO NOT use in production.

USE CASE

This project can be used for:

University assignment
Cybersecurity demo
Portfolio project
Training purpose

AUTHOR

Your Name
Cybersecurity / Web Development Student