from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "change_this_secret_key"   # put any random string here

# ------------ DB CONFIG ------------
db_config = {
    "host": "localhost",
    "user": "root",              # change if different
    "password": "", # CHANGE THIS
    "database": "micro_jobs_db"
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

# ------------ ROUTES ------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/browse-jobs")
def browse_jobs():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        SELECT job_id, title, description, budget, category, created_at
        FROM jobs
        ORDER BY created_at DESC
        LIMIT 20
    """)
    jobs = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("browse_jobs.html", jobs=jobs)


@app.route("/post-job", methods=["GET", "POST"])
def post_job():
    if "user_id" not in session:
        flash("Please login to post a job.", "warning")
        return redirect(url_for("login"))

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        budget = request.form.get("budget")
        category = request.form.get("category")
        deadline = request.form.get("deadline")

        if not (title and description and budget):
            flash("Please fill all required fields", "danger")
            return redirect(url_for("post_job"))

        conn = get_db_connection()
        cur = conn.cursor()

        client_id = session["user_id"]   # use real logged-in user

        cur.execute("""
            INSERT INTO jobs (client_id, title, description, budget, category, deadline)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (client_id, title, description, budget, category, deadline))

        conn.commit()
        cur.close()
        conn.close()

        flash("Job posted successfully!", "success")
        return redirect(url_for("browse_jobs"))

    return render_template("post_job.html")



@app.route("/profile")
def profile():
    if "user_id" not in session:
        flash("Please login to view your profile.", "warning")
        return redirect(url_for("login"))

    return render_template("profile.html")

# ------------ REGISTER ------------

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        role = request.form.get("role")  # 'student' or 'client'

        if not (name and email and password and role):
            flash("Please fill all fields", "danger")
            return redirect(url_for("register"))

        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)

        # check existing email
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        existing = cur.fetchone()
        if existing:
            flash("Email already registered. Please login.", "warning")
            cur.close()
            conn.close()
            return redirect(url_for("login"))

        password_hash = generate_password_hash(password)

        cur.execute("""
            INSERT INTO users (name, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
        """, (name, email, password_hash, role))

        conn.commit()
        cur.close()
        conn.close()

        flash("Account created successfully! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")

# ------------ LOGIN ------------

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        conn = get_db_connection()
        cur = conn.cursor(dictionary=True)

        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()

        cur.close()
        conn.close()

        if user and check_password_hash(user["password_hash"], password):
            # store user in session
            session["user_id"] = user["user_id"]
            session["name"] = user["name"]
            session["role"] = user["role"]
            flash("Logged in successfully!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid email or password", "danger")
            return redirect(url_for("login"))

    return render_template("login.html")

# ------------ LOGOUT ------------

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out.", "info")
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
