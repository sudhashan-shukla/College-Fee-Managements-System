from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from decimal import Decimal
from datetime import datetime

# ✅ Import db from extensions (not from app)
from extensions import db
from models.fee import Fee
from models.payment import Payment

fee_bp = Blueprint('fee', __name__)

@fee_bp.route('/view/<int:id>')
@login_required
def view_fee(id):
    fee = Fee.query.get_or_404(id)
    if current_user.role != 'admin' and fee.student_id != current_user.student.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('index'))
    return render_template('fee/view.html', fee=fee)

@fee_bp.route('/pay/<int:fee_id>', methods=['GET', 'POST'])
@login_required
def pay_fee(fee_id):
    fee = Fee.query.get_or_404(fee_id)
    if current_user.role != 'admin' and fee.student_id != current_user.student.id:
        flash('Unauthorized.', 'danger')
        return redirect(url_for('index'))

    if request.method == 'POST':
        amount_str = request.form.get('amount')
        method = request.form.get('method')

        # Convert to Decimal safely
        try:
            amount = Decimal(amount_str)
        except:
            flash('Invalid amount format.', 'danger')
            return render_template('fee/pay.html', fee=fee)

        # Validate
        if amount <= 0:
            flash('Amount must be greater than zero.', 'danger')
            return render_template('fee/pay.html', fee=fee)
        if amount > fee.balance:
            flash(f'Amount cannot exceed the balance of ₹{fee.balance}.', 'danger')
            return render_template('fee/pay.html', fee=fee)

        # Create payment
        payment = Payment(
            student_id=fee.student_id,
            fee_id=fee.id,
            amount=amount,
            method=method,
            status='completed',
            payment_date=datetime.utcnow()
        )
        db.session.add(payment)

        # Update fee – Decimal addition works now
        fee.paid_amount += amount
        if fee.paid_amount >= fee.total_amount:
            fee.status = 'paid'
        else:
            fee.status = 'partial'
        db.session.commit()

        flash('Payment successful!', 'success')
        return redirect(url_for('student.fee_details'))

    return render_template('fee/pay.html', fee=fee)