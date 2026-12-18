import os
from flask import Flask, render_template

from database import init_db, migrate_database

from routes.auth import auth_bp
from routes.user import user_bp
from routes.admin import admin_bp


app = Flask(__name__)

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "local-development-key-change-before-hosting"
)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("RENDER") == "true"
)


app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(admin_bp)


@app.route("/")
def home():
    return render_template("index.html")


# Initialize the database once when the application starts.
init_db()
migrate_database()


if __name__ == "__main__":
    app.run(debug=True)
