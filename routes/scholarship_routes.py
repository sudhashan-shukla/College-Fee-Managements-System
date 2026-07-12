from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.scholarship import Scholarship
from models.scholarship_application import ScholarshipApplication
from utils.helper import admin_required

scholarship_bp = Blueprint('scholarship', __name__)

@scholarship_bp.route('/list')
@login_required
def list_scholarships():
    scholarships = Scholarship.query.filter_by(is_active=True).all()
    return render_template('scholarship/list.html', scholarships=scholarships)

@scholarship_bp.route('/apply/<int:id>', methods=['GET', 'POST'])
@login_required
def apply(id):
    scholarship = Scholarship.query.get_or_404(id)
    if current_user.role != 'student':
        flash('Only students can apply.', 'danger')
        return redirect(url_for('scholarship.list_scholarships'))
    # Reuse the same logic as student.apply_scholarship but as a separate endpoint
    if request.method == 'POST':
        existing = ScholarshipApplication.query.filter_by(
            student_id=current_user.student.id,
            scholarship_id=id
        ).first()
        if existing:
            flash('Already applied.', 'warning')
            return redirect(url_for('scholarship.list_scholarships'))
        # File upload similar
        # For brevity, we redirect to student's apply page
        return redirect(url_for('student.apply_scholarship', scholarship_id=id))
    return render_template('scholarship/apply.html', scholarship=scholarship)