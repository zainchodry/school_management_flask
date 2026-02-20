from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    FloatField,
    SelectField,
    IntegerField,
    FileField,
)
from wtforms.validators import DataRequired, Email, Length, Optional, EqualTo

class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo('password', message='Passwords must match')])
    role = SelectField(
        "Role",
        choices=[
            ("STUDENT", "Student"),
            ("TEACHER", "Teacher"),
            ("ADMIN", "Admin"),
        ],
    )
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


class ChangePasswordForm(FlaskForm):
    old_password = PasswordField("Old Password", validators=[DataRequired()])
    new_password = PasswordField(
        "New Password", validators=[DataRequired(), Length(min=6)]
    )
    confirm_password = PasswordField(
        "Confirm Password", validators=[DataRequired(), EqualTo('new_password', message='Passwords must match')]
    )
    submit = SubmitField("Change Password")


class ResetPasswordForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    new_password = PasswordField(
        "New Password", validators=[DataRequired(), Length(min=6)]
    )
    confirm_password = PasswordField(
        "Confirm Password", validators=[DataRequired(), EqualTo('new_password', message='Passwords must match')]
    )
    submit = SubmitField("Reset Password")

class ProfileUpdateForm(FlaskForm):
    phone = StringField("Phone", validators=[Optional()])
    address = StringField("Address", validators=[Optional()])
    image = FileField("Profile Image", validators=[Optional()])
    submit = SubmitField("Update Profile")

class SchoolClassForm(FlaskForm):
    name = StringField("Class Name", validators=[DataRequired()])
    submit = SubmitField("Save Class")

class SectionForm(FlaskForm):
    name = StringField("Section Name", validators=[DataRequired()])
    class_id = SelectField("Class", coerce=int, validators=[DataRequired()])
    submit = SubmitField("Save Section")

class SubjectForm(FlaskForm):
    name = StringField("Subject Name", validators=[DataRequired()])
    code = StringField("Subject Code", validators=[DataRequired()])
    submit = SubmitField("Save Subject")

class StudentForm(FlaskForm):
    user_id = SelectField("Student User", coerce=int, validators=[DataRequired()])
    roll_no = StringField("Roll Number", validators=[DataRequired()])
    class_id = SelectField("Class", coerce=int, validators=[DataRequired()])
    section_id = SelectField("Section", coerce=int, validators=[DataRequired()])
    submit = SubmitField("Save Student")

class TeacherForm(FlaskForm):
    user_id = SelectField("Teacher User", coerce=int, validators=[DataRequired()])
    qualification = StringField("Qualification", validators=[DataRequired()])
    experience = IntegerField("Experience (years)", validators=[DataRequired()])
    submit = SubmitField("Save Teacher")

class FeeStructureForm(FlaskForm):
    name = StringField("Fee Name", validators=[DataRequired()])
    amount = FloatField("Amount", validators=[DataRequired()])
    description = StringField("Description", validators=[Optional()])
    submit = SubmitField("Save Fee Structure")

class StudentFeeForm(FlaskForm):
    student_id = SelectField("Student", coerce=int, validators=[DataRequired()])
    fee_structure_id = SelectField(
        "Fee Structure", coerce=int, validators=[DataRequired()]
    )
    total_amount = FloatField("Total Amount", validators=[DataRequired()])
    submit = SubmitField("Assign Fee")

class PaymentForm(FlaskForm):
    amount = FloatField("Amount", validators=[DataRequired()])
    method = SelectField(
        "Payment Method",
        choices=[
            ("CASH", "Cash"),
            ("BANK", "Bank Transfer"),
            ("CARD", "Card"),
        ],
        validators=[DataRequired()],
    )
    submit = SubmitField("Pay Fee")

class StudentSearchForm(FlaskForm):
    keyword = StringField("Search Student", validators=[Optional()])
    class_id = SelectField("Class", coerce=int, validators=[Optional()])
    submit = SubmitField("Search")

class PaymentFilterForm(FlaskForm):
    method = SelectField(
        "Payment Method",
        choices=[
            ("", "All"),
            ("CASH", "Cash"),
            ("BANK", "Bank"),
            ("CARD", "Card"),
        ],
    )
    submit = SubmitField("Filter")
