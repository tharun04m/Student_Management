from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# 🔗 MySQL Connection (change password here)
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="studentdb"
)

cursor = db.cursor()

# 🏠 Home page (READ)
@app.route("/")
def index():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    return render_template("index.html", students=data)

# ➕ ADD student
@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    age = request.form["age"]
    course = request.form["course"]
    email = request.form["email"]

    sql = "INSERT INTO students (name, age, course, email) VALUES (%s, %s, %s, %s)"
    values = (name, age, course, email)

    cursor.execute(sql, values)
    db.commit()

    return redirect("/")

# ❌ DELETE student
@app.route("/delete/<int:id>")
def delete(id):
    sql = "DELETE FROM students WHERE id=%s"
    cursor.execute(sql, (id,))
    db.commit()
    return redirect("/")

# 🚀 Run app
if __name__ == "__main__":
    app.run(debug=True)