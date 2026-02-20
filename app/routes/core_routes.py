from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.extensions import db
from app.utils.decorators import role_required
from app.models import (
    Profile,
    SchoolClass,
    Section,
    Subject,
    Student,
    Teacher,
    User,
)
from app.forms import (
    ProfileUpdateForm,
    SchoolClassForm,
    SectionForm,
    SubjectForm,
    StudentForm,
    TeacherForm,
)

core_bp = Blueprint("core", __name__)

@core_bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("core.dashboard"))
    return redirect(url_for("auth.login"))

@core_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "ADMIN":
        return render_template("dashboard/admin_dashboard.html")
    elif current_user.role == "TEACHER":
        return render_template("dashboard/teacher_dashboard.html")
    else:
        return render_template("dashboard/student_dashboard.html")

@core_bp.route("/profile", methods=["GET", "POST"])
@login_required
def update_profile():
    profile = current_user.profile
    form = ProfileUpdateForm(obj=profile)

    if form.validate_on_submit():
        profile.phone = form.phone.data
        profile.address = form.address.data
        db.session.commit()
        flash("Profile updated successfully")

    return render_template("core/profile.html", form=form)

@core_bp.route("/classes")
@login_required
@role_required("ADMIN")
def class_list():
    classes = SchoolClass.query.all()
    return render_template("core/classes/list.html", classes=classes)

@core_bp.route("/classes/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def class_create():
    form = SchoolClassForm()

    if form.validate_on_submit():
        obj = SchoolClass(name=form.name.data)
        db.session.add(obj)
        db.session.commit()
        flash("Class created")
        return redirect(url_for("core.class_list"))

    return render_template("core/classes/form.html", form=form)

@core_bp.route("/classes/<int:id>/edit", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def class_edit(id):
    obj = SchoolClass.query.get_or_404(id)
    form = SchoolClassForm(obj=obj)

    if form.validate_on_submit():
        obj.name = form.name.data
        db.session.commit()
        flash("Class updated")
        return redirect(url_for("core.class_list"))

    return render_template("core/classes/form.html", form=form)

@core_bp.route("/classes/<int:id>/delete")
@login_required
@role_required("ADMIN")
def class_delete(id):
    obj = SchoolClass.query.get_or_404(id)
    db.session.delete(obj)
    db.session.commit()
    flash("Class deleted")
    return redirect(url_for("core.class_list"))

@core_bp.route("/sections")
@login_required
@role_required("ADMIN")
def section_list():
    sections = Section.query.all()
    return render_template("core/sections/list.html", sections=sections)

@core_bp.route("/sections/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def section_create():
    form = SectionForm()
    form.class_id.choices = [(c.id, c.name) for c in SchoolClass.query.all()]

    if form.validate_on_submit():
        obj = Section(
            name=form.name.data,
            class_id=form.class_id.data,
        )
        db.session.add(obj)
        db.session.commit()
        flash("Section created")
        return redirect(url_for("core.section_list"))

    return render_template("core/sections/form.html", form=form)

@core_bp.route("/subjects")
@login_required
@role_required("ADMIN", "TEACHER")
def subject_list():
    data = Subject.query.all()
    return render_template("core/subjects/list.html", subjects=data)

@core_bp.route("/subjects/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def subject_create():
    form = SubjectForm()

    if form.validate_on_submit():
        obj = Subject(
            name=form.name.data,
            code=form.code.data,
        )
        db.session.add(obj)
        db.session.commit()
        flash("Subject created")
        return redirect(url_for("core.subject_list"))

    return render_template("core/subjects/form.html", form=form)

@core_bp.route("/students")
@login_required
@role_required("ADMIN", "TEACHER")
def student_list():
    students = Student.query.all()
    return render_template("core/students/list.html", students=students)

@core_bp.route("/students/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def student_create():
    form = StudentForm()

    form.user_id.choices = [
        (u.id, u.username)
        for u in User.query.filter_by(role="STUDENT").all()
    ]
    form.class_id.choices = [(c.id, c.name) for c in SchoolClass.query.all()]
    form.section_id.choices = [(s.id, s.name) for s in Section.query.all()]

    if form.validate_on_submit():
        obj = Student(
            user_id=form.user_id.data,
            roll_no=form.roll_no.data,
            class_id=form.class_id.data,
            section_id=form.section_id.data,
        )
        db.session.add(obj)
        db.session.commit()
        flash("Student created")
        return redirect(url_for("core.student_list"))

    return render_template("core/students/form.html", form=form)

@core_bp.route("/teachers")
@login_required
@role_required("ADMIN")
def teacher_list():
    teachers = Teacher.query.all()
    return render_template("core/teachers/list.html", teachers=teachers)

@core_bp.route("/teachers/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def teacher_create():
    form = TeacherForm()

    form.user_id.choices = [
        (u.id, u.username)
        for u in User.query.filter_by(role="TEACHER").all()
    ]

    if form.validate_on_submit():
        obj = Teacher(
            user_id=form.user_id.data,
            qualification=form.qualification.data,
            experience=form.experience.data,
        )
        db.session.add(obj)
        db.session.commit()
        flash("Teacher created")
        return redirect(url_for("core.teacher_list"))

    return render_template("core/teachers/form.html", form=form)

