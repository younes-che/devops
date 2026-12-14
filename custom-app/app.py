import os
import time
from functools import wraps

import psycopg
from authlib.integrations.flask_client import OAuth
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__, static_url_path="/dashboard/static")
app.secret_key = os.environ["FLASK_SECRET_KEY"]

app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax"
)

DATABASE_URL = os.environ["DATABASE_URL"]

oauth = OAuth(app)

oauth.register(
    name="authentik",
    client_id=os.environ["OIDC_CLIENT_ID"],
    client_secret=os.environ["OIDC_CLIENT_SECRET"],
    server_metadata_url=os.environ["OIDC_CONFIGURATION_URL"],
    client_kwargs={"scope": "openid profile email"}
)


def get_connection():
    return psycopg.connect(DATABASE_URL)


def init_database():
    for attempt in range(10):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS services (
                            id SERIAL PRIMARY KEY,
                            name VARCHAR(100) NOT NULL,
                            url VARCHAR(255) NOT NULL,
                            status VARCHAR(30) NOT NULL
                        )
                    """)
            return
        except psycopg.OperationalError:
            if attempt == 9:
                raise
            time.sleep(3)


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


@app.route("/dashboard/login")
def login():
    return oauth.authentik.authorize_redirect(
        os.environ["OIDC_REDIRECT_URI"]
    )


@app.route("/dashboard/auth/callback")
def auth_callback():
    token = oauth.authentik.authorize_access_token()
    session["user"] = token["userinfo"]
    return redirect(url_for("index"))


@app.route("/dashboard/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard/")
@login_required
def index():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, url, status FROM services ORDER BY id"
            )
            services = cursor.fetchall()

    return render_template(
        "index.html",
        services=services,
        user=session["user"]
    )


@app.route("/dashboard/add", methods=["POST"])
@login_required
def add_service():
    name = request.form.get("name", "").strip()
    url = request.form.get("url", "").strip()

    if name and url:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO services (name, url, status)
                    VALUES (%s, %s, %s)
                    """,
                    (name, url, "Unknown")
                )

    return redirect(url_for("index"))


@app.route("/health")
def health():
    try:
        with get_connection() as connection:
            connection.execute("SELECT 1")
        return {"status": "healthy", "database": "connected"}, 200
    except psycopg.Error:
        return {"status": "unhealthy", "database": "disconnected"}, 503


if __name__ == "__main__":
    init_database()
    app.run(host="0.0.0.0", port=5000)
