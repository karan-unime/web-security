from flask import Flask, render_template, request, redirect, session
import sqlite3
import secrets

app = Flask(__name__)
app.secret_key = "dev_secret"

DB = "users.db"

# ---------------- DATABASE ----------------
def get_db():
    return sqlite3.connect(DB)

def init_db():
    with get_db() as conn:
        c = conn.cursor()

        c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT,
            email TEXT
        )
        """)

        c.execute("""
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT,
            content TEXT
        )
        """)

        c.execute(
            "INSERT OR IGNORE INTO users VALUES (1, 'admin', 'admin123', 'admin@example.com')"
        )

        conn.commit()

# ---------------- LOGIN (SQLi ATTACK & DEFENSE) ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]
        db = get_db()

        # SQL INJECTION (ATTACK)
        # query = f"SELECT * FROM users WHERE username='{user}' AND password='{pwd}'"
        # result = db.execute(query).fetchone()

        # SQL INJECTION (DEFENSE)
        result = db.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (user, pwd)
        ).fetchone()

        if result:
            session["user"] = user
            return redirect("/dashboard")

    return render_template("login.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html", user=session["user"])

# ---------------- BLOG (XSS ATTACK & DEFENSE) ----------------
@app.route("/blog", methods=["GET", "POST"])
def blog():
    if "user" not in session:
        return redirect("/")

    db = get_db()

    if request.method == "POST":
        content = request.form["content"]

        # STORED XSS (ATTACK)
        db.execute(
            "INSERT INTO comments (user, content) VALUES (?, ?)",
            (session["user"], content)
        )
        db.commit()

        # 🟢 STORED XSS (DEFENSE)
        # safe_content = content.replace("<", "&lt;").replace(">", "&gt;")
        # db.execute(
        #     "INSERT INTO comments (user, content) VALUES (?, ?)",
        #     (session["user"], safe_content)
        # )
        # db.commit()

    comments = db.execute(
        "SELECT user, content FROM comments"
    ).fetchall()

    return render_template("blog.html", user=session["user"], comments=comments)

# ---------------- SETTINGS (CSRF ATTACK & DEFENSE) ----------------
@app.route("/settings", methods=["GET", "POST"])
def settings():
    if "user" not in session:
        return redirect("/")

    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(16)

    db = get_db()

    if request.method == "POST":

        # 🟢 CSRF DEFENSE (ENABLE THIS CHECK)
        if session["csrf_token"] != request.form.get("csrf_token"):
            return "CSRF Attack Detected", 400

        email = request.form["email"]
        db.execute(
            "UPDATE users SET email=? WHERE username=?",
            (email, session["user"])
        )
        db.commit()

    user = db.execute(
        "SELECT email FROM users WHERE username=?",
        (session["user"],)
    ).fetchone()

    return render_template(
        "settings.html",
        email=user[0],
        csrf_token=session["csrf_token"]
    )

# ---------------- ADMIN (VIEW DATABASE) ----------------
@app.route("/admin")
def admin():
    if "user" not in session:
        return redirect("/")

    db = get_db()
    users = db.execute(
        "SELECT id, username, password, email FROM users"
    ).fetchall()

    return render_template("admin.html", users=users)

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------------- MAIN ----------------
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
