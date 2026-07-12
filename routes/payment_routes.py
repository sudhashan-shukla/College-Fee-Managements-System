from flask import Blueprint, render_template, flash, redirect, url_for
from flask_login import login_required, current_user
from models.payment import Payment

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/details/<int:id>')
@login_required
def details(id):
    payment = Payment.query.get_or_404(id)
    if current_user.role != 'admin' and payment.student_id != current_user.student.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('index'))
    return render_template('payment/details.html', payment=payment)

@payment_bp.route('/receipt/<int:id>')
@login_required
def receipt(id):
    payment = Payment.query.get_or_404(id)
    if current_user.role != 'admin' and payment.student_id != current_user.student.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('index'))
    return render_template('payment/receipt.html', payment=payment)