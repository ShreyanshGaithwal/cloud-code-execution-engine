from flask import Flask, render_template, request, jsonify, redirect, session
from flask_sqlalchemy import SQLAlchemy

from executor import execute_code
from security import is_safe_code

app = Flask(__name__)

# =========================
# SECRET KEY
# =========================

app.secret_key = "cloud_secret_key"


# =========================
# DATABASE CONFIG
# =========================

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

DB = SQLAlchemy(app)


# =========================
# USER MODEL
# =========================

class User(DB.Model):
    id = DB.Column(DB.Integer, primary_key=True)

    username = DB.Column(
        DB.String(100),
        unique=True,
        nullable=False
    )

    password = DB.Column(
        DB.String(100),
        nullable=False
    )


# =========================
# CREATE DATABASE
# =========================

with app.app_context():
    DB.create_all()


# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():
    return render_template(
        "index.html",
        username=session.get("username")
    )


# =========================
# SIGNUP
# =========================

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        # Check existing user
        existing_user = User.query.filter_by(
            username=username
        ).first()

        if existing_user:
            return "Username already exists"

        # Create new user
        new_user = User(
            username=username,
            password=password
        )

        DB.session.add(new_user)
        DB.session.commit()

        return redirect("/login")

    return render_template("signup.html")


# =========================
# LOGIN
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        # Find user
        user = User.query.filter_by(
            username=username,
            password=password
        ).first()

        if user:

            session["user_id"] = user.id
            session["username"] = user.username

            return redirect("/")

        return "Invalid username or password"

    return render_template("login.html")


# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# =========================
# RUN CODE
# =========================

@app.route("/run", methods=["POST"])
def run_code():

    code = request.form.get("code")
    language = request.form.get("language")

    if not code or not code.strip():
        return jsonify({
            "output": "⚠️ No code provided"
        })

    # Security check
    if not is_safe_code(code, language):
        return jsonify({
            "output": "⚠️ Unsafe code detected!"
        })

    # Execute code
    output = execute_code(code, language)

    return jsonify({
        "output": output
    })


# =========================
# MAIN
# =========================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )