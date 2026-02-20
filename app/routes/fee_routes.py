from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app.extensions import db
from app.utils.decorators import role_required
from app.models import FeeStructure, StudentFee, Payment, User
from app.forms import FeeStructureForm, StudentFeeForm, PaymentForm

fee_bp = Blueprint("fees", __name__)

@fee_bp.route("/fee-structures")
@login_required
@role_required("ADMIN")
def fee_structure_list():
    data = FeeStructure.query.all()
    return render_template("fees/structures/list.html", data=data)


@fee_bp.route("/fee-structures/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def fee_structure_create():
    form = FeeStructureForm()

    if form.validate_on_submit():
        obj = FeeStructure(
            name=form.name.data,
            amount=form.amount.data,
            description=form.description.data,
        )
        db.session.add(obj)
        db.session.commit()
        flash("Fee structure created")
        return redirect(url_for("fees.fee_structure_list"))

    return render_template("fees/structures/form.html", form=form)

@fee_bp.route("/student-fees")
@login_required
def student_fee_list():
    if current_user.role == "ADMIN":
        data = StudentFee.query.all()
    else:
        data = StudentFee.query.filter_by(student_id=current_user.id).all()
    return render_template("fees/student_fees/list.html", data=data)

@fee_bp.route("/student-fees/create", methods=["GET", "POST"])
@login_required
@role_required("ADMIN")
def student_fee_create():
    form = StudentFeeForm()

    form.student_id.choices = [
        (u.id, u.username)
        for u in User.query.filter_by(role="STUDENT").all()
    ]
    form.fee_structure_id.choices = [
        (f.id, f.name) for f in FeeStructure.query.all()
    ]

    if form.validate_on_submit():
        obj = StudentFee(
            student_id=form.student_id.data,
            fee_structure_id=form.fee_structure_id.data,
            total_amount=form.total_amount.data,
        )
        db.session.add(obj)
        db.session.commit()
        flash("Fee assigned")
        return redirect(url_for("fees.student_fee_list"))

    return render_template("fees/student_fees/form.html", form=form)

@fee_bp.route("/payments/<int:id>", methods=["GET", "POST"])
@login_required
def make_payment(id):
    student_fee = StudentFee.query.get_or_404(id)
    form = PaymentForm()

    if form.validate_on_submit():
        payment = Payment(
            student_fee_id=student_fee.id,
            amount=form.amount.data,
            method=form.method.data,
        )
        db.session.add(payment)

        student_fee.paid_amount += form.amount.data
        db.session.commit()

        flash("Payment successful")
        return redirect(url_for("fees.student_fee_list"))

    return render_template(
        "fees/payments/form.html",
        form=form,
        student_fee=student_fee,
    )
