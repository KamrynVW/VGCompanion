from datetime import datetime
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from waitress import serve
import threading
import webbrowser

# Make the Flask Server
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///vgcompanion.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Teams(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.Integer, unique=True, nullable=False)

    def __repr__(self):
        return f"<Team {self.team_id}>"

@app.route("/")
def landing_page():
    return render_template("index.html")

@app.route("/battle")
def battle_log_page():
    has_teams = db.session.query(Teams.id).first() is not None
    if not has_teams:
        return render_template("index.html", error="No teams found. Please add a team to use the battle log.")
    return "Battle log page placeholder"

@app.route("/team")
def team_create_page():
    return render_template("team_create.html")

# Open the browser to the Flask Server (should be portable)
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")
   
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    threading.Timer(1.5, open_browser).start()
    serve(app, host="127.0.0.1", port=5000)