from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from extensions import db
from models.student import Student
from models.fee import Fee
from models.payment import Payment
from models.scholarship import Scholarship
from models.scholarship_application import ScholarshipApplication
from models.notification import Notification
from datetime import datetime
import os

student_bp = Blueprint('student', __name__)

@student_bp.route('/dashboard')
@login_required
def dashboard():
    student = current_user.student
    fees = Fee.query.filter_by(student_id=student.id).all()
    total_due = sum(f.total_amount for f in fees)
    paid = sum(f.paid_amount for f in fees)
    pending = total_due - paid
    scholarship_count = ScholarshipApplication.query.filter_by(student_id=student.id).count()
    notifications = Notification.query.filter_by(user_id=current_user.id, read_status=False).count()
    return render_template('student/dashboard.html',
                           fee_data={'total_due': total_due, 'paid': paid, 'pending': pending},
                           scholarship_count=scholarship_count,
                           notifications=notifications)

@student_bp.route('/profile')
@login_required
def profile():
    return render_template('student/profile.html', student=current_user.student)

@student_bp.route('/fee_details')
@login_required
def fee_details():
    student = current_user.student
    fees = Fee.query.filter_by(student_id=student.id).all()
    return render_template('student/fee_details.html', fees=fees)

@student_bp.route('/payment_history')
@login_required
def payment_history():
    student = current_user.student
    payments = Payment.query.filter_by(student_id=student.id).order_by(Payment.payment_date.desc()).all()
    return render_template('student/payment_history.html', payments=payments)

@student_bp.route('/scholarship')
@login_required
def scholarship():
    scholarships = Scholarship.query.filter_by(is_active=True).all()
    applications = ScholarshipApplication.query.filter_by(student_id=current_user.student.id).all()
    return render_template('student/scholarship.html', scholarships=scholarships, applications=applications)

@student_bp.route('/apply_scholarship/<int:scholarship_id>', methods=['GET', 'POST'])
@login_required
def apply_scholarship(scholarship_id):
    scholarship = Scholarship.query.get_or_404(scholarship_id)
    if request.method == 'POST':
        # Check if already applied
        existing = ScholarshipApplication.query.filter_by(
            student_id=current_user.student.id,
            scholarship_id=scholarship_id
        ).first()
        if existing:
            flash('You have already applied for this scholarship.', 'warning')
            return redirect(url_for('student.scholarship'))
        # Handle file upload
        documents = request.files.get('documents')
        doc_path = None
        if documents and documents.filename:
            filename = f"{current_user.id}_{scholarship_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
            upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], 'scholarship_docs')
            os.makedirs(upload_dir, exist_ok=True)
            documents.save(os.path.join(upload_dir, filename))
            doc_path = filename
        application = ScholarshipApplication(
            student_id=current_user.student.id,
            scholarship_id=scholarship_id,
            documents=doc_path,
            status='pending'
        )
        db.session.add(application)
        db.session.commit()
        flash('Application submitted successfully.', 'success')
        return redirect(url_for('student.scholarship'))
    return render_template('student/apply_scholarship.html', scholarship=scholarship)

@student_bp.route('/notifications')
@login_required
def notifications():
    notifs = Notification.query.filter_by(user_id=current_user.id).order_by(Notification.created_at.desc()).all()
    for n in notifs:
        n.read_status = True
    db.session.commit()
    return render_template('student/notifications.html', notifications=notifs)

@student_bp.route('/receipt/<int:payment_id>')
@login_required
def receipt(payment_id):
    payment = Payment.query.get_or_404(payment_id)
    if payment.student_id != current_user.student.id:
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('student.dashboard'))
    return render_template('student/receipt.html', payment=payment)