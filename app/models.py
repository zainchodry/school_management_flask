from datetime import datetime
from flask_login import UserMixin
from app.extensions import db, login_manager
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    role = db.Column(db.String(20), default="STUDENT")
    is_active = db.Column(db.Boolean, default=True)

    profile = db.relationship("Profile", backref="user", uselist=False)


class Profile(db.Model):
    __tablename__ = "profiles"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(255))
    image = db.Column(db.String(255))



class SchoolClass(db.Model):
    __tablename__ = "classes"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True)


class Section(db.Model):
    __tablename__ = "sections"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(10))
    class_id = db.Column(db.Integer, db.ForeignKey("classes.id"))

    school_class = db.relationship("SchoolClass")


class Subject(db.Model):
    __tablename__ = "subjects"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    code = db.Column(db.String(20))


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    roll_no = db.Column(db.String(50), unique=True)
    class_id = db.Column(db.Integer, db.ForeignKey("classes.id"))
    section_id = db.Column(db.Integer, db.ForeignKey("sections.id"))

    user = db.relationship("User")
    school_class = db.relationship("SchoolClass")
    section = db.relationship("Section")


class Teacher(db.Model):
    __tablename__ = "teachers"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    qualification = db.Column(db.String(100))
    experience = db.Column(db.Integer)

    user = db.relationship("User")


class FeeStructure(db.Model):
    __tablename__ = "fee_structures"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150))
    amount = db.Column(db.Float)
    description = db.Column(db.Text)


class StudentFee(db.Model):
    __tablename__ = "student_fees"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    fee_structure_id = db.Column(db.Integer, db.ForeignKey("fee_structures.id"))
    total_amount = db.Column(db.Float)
    paid_amount = db.Column(db.Float, default=0)

    student = db.relationship("User")
    fee_structure = db.relationship("FeeStructure")

    @property
    def balance(self):
        return self.total_amount - self.paid_amount


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.Integer, primary_key=True)
    student_fee_id = db.Column(db.Integer, db.ForeignKey("student_fees.id"))
    amount = db.Column(db.Float)
    method = db.Column(db.String(50))
    paid_at = db.Column(db.DateTime, default=datetime.utcnow)

    student_fee = db.relationship("StudentFee", backref="payments")
