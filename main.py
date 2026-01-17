from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
# Sample data
students = [
    {"id": 1, "name": "Alice", "grade": "A"},
    {"id": 2, "name": "Bob", "grade": "B"},
    {"id": 3, "name": "Charlie", "grade": "A+"},
]

@app.get("/")
def home():
    return "Welcome to Flask"

@app.get("/location/<name>")
def display_location(name):
    # context = {
    #     "name":"Dhaka",
    #     "fav":"Sangshad Bhaban"
    # }
    fav = request.args.get("fav","Mango")
    return render_template("location.html",name=name,fav=fav)
    # return render_template("location.html",**context)


# 2. Render template with data
@app.get("/students")
def show_students():
    """Render template and pass data to it"""
    return render_template("students.html", students=students)

# 3. Return JSON data
@app.get("/api/students")
def get_students_json():
    """Return data as JSON (REST API)"""
    return jsonify(students)

# 4. GET request with query parameters
@app.get("/search")
def search_student():
    """Accept GET parameters from query string"""
    name = request.args.get("name", "No name provided")
    grade = request.args.get("grade", "All grades")
    
    return jsonify({
        "message": f"Searching for students with name='{name}' and grade='{grade}'"
    })


# 6. Display individual student (URL parameter)
@app.get("/student/<int:student_id>")
def get_student(student_id):
    """Route with URL parameter - get specific student by ID"""
    student = next((s for s in students if s["id"] == student_id), None)
    
    if student:
        return render_template("student_detail.html", student=student)
    else:
        return f"Student with ID {student_id} not found!", 404

# 5. POST request with form data
@app.get("/add-student")
def show_add_student_form():
    """Show the add student form (GET request)"""
    return render_template("add_student.html", success=False)

@app.post("/add-student")
def add_student():
    """Process form data (POST request)"""
    # Get form data from POST request
    student_name = request.form.get("name")
    student_grade = request.form.get("grade")
    
    # Add to our list
    new_id = max([s["id"] for s in students]) + 1 if students else 1
    students.append({"id": new_id, "name": student_name, "grade": student_grade})
    
    return render_template(
        "add_student.html",
        success=True,
        message=f"Student '{student_name}' added successfully!",
        students=students
    )
    
# 7. Demo page showing all endpoints
@app.get("/demo")
def demo():
    """Show all available endpoints"""
    endpoints = [
        ("GET", "/", "Simple text response"),
        ("GET", "/students", "Render template with data"),
        ("GET", "/api/students", "Return JSON data"),
        ("GET", "/search?name=Alice&grade=A", "GET with query parameters"),
        ("GET/POST", "/add-student", "Form handling (GET shows form, POST processes it)"),
        ("GET", "/student/1", "URL parameter - get student by ID"),
        ("GET", "/demo", "This page"),
    ]
    return render_template("demo.html", endpoints=endpoints)

def main():
    print("Hello from flask-demo!")
    app.run(debug=True)


if __name__ == "__main__":
    main()
