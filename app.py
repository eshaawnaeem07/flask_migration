from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__) 
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"

db = SQLAlchemy(app)  # Initialize SQLAlchemy
migrate = Migrate(app, db)
#input validation starts here
@app.route("/")
def home():
    return "Welcome to the User Management System!"

@app.route("/users")
def users():
    all_users = User.query.all()
    user_list = [{"id": user.id, "username": user.username, "fullname": user.fullname} for user in all_users]
    return {"users": user_list}

@app.route("/submit", methods=["POST", "GET"])
def submit():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        fullname = request.form.get("fullname")

        new_user = User(username=username, password=password, fullname=fullname)
        db.session.add(new_user)
        db.session.commit()
        return "User added successfully!"
# Migration commands:
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(80), nullable=False)
    fullname = db.Column(db.String(120), nullable=False)

if __name__ == "__main__":
    app.run(debug=True)
