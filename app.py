from flask import Flask, request, jsonify
from models import db, Student, Course

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()


# ------------------------
# Add Student
# ------------------------
@app.route("/add_student", methods=["POST"])
def add_student():
    data = request.get_json()

    new_student = Student(
        name=data["name"],
        email=data["email"]
    )

    db.session.add(new_student)
    db.session.commit()

    return jsonify({"message": "Student added successfully"})


# ------------------------
# Add Course
# ------------------------
@app.route("/add_course", methods=["POST"])
def add_course():
    data = request.get_json()

    new_course = Course(
        name=data["name"],
        instructor=data["instructor"]
    )

    db.session.add(new_course)
    db.session.commit()

    return jsonify({"message": "Course added successfully"})


# ------------------------
# Enroll Student in Course
# ------------------------
@app.route("/enroll", methods=["POST"])
def enroll():
    data = request.get_json()

    student = Student.query.get(data["student_id"])
    course = Course.query.get(data["course_id"])

    if not student or not course:
        return jsonify({"error": "Student or Course not found"}), 404

    student.courses.append(course)
    db.session.commit()

    return jsonify({"message": "Enrollment successful"})


# ------------------------
# Get All Students
# ------------------------
@app.route("/students")
def get_students():
    students = Student.query.all()
    return jsonify([student.to_dict() for student in students])


# ------------------------
# Get All Courses
# ------------------------
@app.route("/courses")
def get_courses():
    courses = Course.query.all()
    return jsonify([course.to_dict() for course in courses])


if __name__ == "__main__":
    app.run(debug=True)
