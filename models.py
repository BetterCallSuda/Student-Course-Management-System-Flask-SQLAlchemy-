from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Association table (Many-to-Many)
student_course = db.Table(
    "student_course",
    db.Column("student_id", db.Integer, db.ForeignKey("student.id")),
    db.Column("course_id", db.Integer, db.ForeignKey("course.id"))
)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    courses = db.relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )

    def __repr__(self):
        return f"<Student {self.name}>"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "courses": [course.name for course in self.courses]
        }


class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    instructor = db.Column(db.String(100), nullable=False)

    students = db.relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )

    def __repr__(self):
        return f"<Course {self.name}>"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "instructor": self.instructor,
            "students": [student.name for student in self.students]
        }
