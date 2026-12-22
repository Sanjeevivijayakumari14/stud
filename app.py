
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return render_template("index.html", students=students)


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    register = request.form["register"]
    department = request.form["department"]
    year = request.form["year"]

    students.append({
        "name": name,
        "register": register,
        "department": department,
        "year": year
    })

    return redirect(url_for("home"))


@app.route("/search", methods=["POST"])
def search_student():
    register = request.form["register"]

    result = [
        student for student in students
        if student["register"] == register
    ]

    return render_template(
        "index.html",
        students=students,
        result=result
    )


@app.route("/delete/<register>")
def delete_student(register):
    global students

    students = [
        student for student in students
        if student["register"] != register
    ]

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
