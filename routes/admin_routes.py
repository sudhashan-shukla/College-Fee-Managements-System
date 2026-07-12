from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.student import Student
from models.department import Department
from models.semester import Semester
from models.fee import Fee
from models.payment import Payment
from models.scholarship import Scholarship
from models.scholarship_application import ScholarshipApplication
from models.user import User
from utils.helper import admin_required
from datetime import datetime

admin_bp = Blueprint('admin', __name__)

# ---------- Dashboard ----------
@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_students = Student.query.count()
    total_fees_collected = db.session.query(db.func.sum(Payment.amount)).scalar() or 0
    pending_fees = db.session.query(db.func.sum(Fee.total_amount - Fee.paid_amount)).filter(Fee.status != 'paid').scalar() or 0
    active_scholarships = Scholarship.query.filter_by(is_active=True).count()
    return render_template('admin/dashboard.html',
                           total_students=total_students,
                           total_fees_collected=total_fees_collected,
                           pending_fees=pending_fees,
                           active_scholarships=active_scholarships)

# ---------- Student Management ----------
@admin_bp.route('/students')
@login_required
@admin_required
def students():
    students = Student.query.all()
    return render_template('admin/students.html', students=students)

@admin_bp.route('/add_student', methods=['GET', 'POST'])
@login_required
@admin_required
def add_student():
    departments = Department.query.all()
    semesters = Semester.query.all()
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        dob = request.form.get('dob')
        gender = request.form.get('gender')
        phone = request.form.get('phone')
        address = request.form.get('address')
        department_id = request.form.get('department_id')
        semester_id = request.form.get('semester_id')
        current_year = request.form.get('current_year', 1)

        # Check existing user
        if User.query.filter_by(email=email).first():
            flash('Email already exists.', 'danger')
            return render_template('admin/add_student.html', departments=departments, semesters=semesters)
        if User.query.filter_by(username=username).first():
            flash('Username taken.', 'danger')
            return render_template('admin/add_student.html', departments=departments, semesters=semesters)

        # Create user
        user = User(username=username, email=email, role='student')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        # Create student
        student = Student(
            user_id=user.id,
            first_name=first_name,
            last_name=last_name,
            dob=datetime.strptime(dob, '%Y-%m-%d') if dob else None,
            gender=gender,
            phone=phone,
            address=address,
            department_id=int(department_id) if department_id else None,
            semester_id=int(semester_id) if semester_id else None,
            current_year=int(current_year)
        )
        db.session.add(student)
        db.session.commit()
        flash('Student added successfully!', 'success')
        return redirect(url_for('admin.students'))
    return render_template('admin/add_student.html', departments=departments, semesters=semesters)

@admin_bp.route('/edit_student/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_student(id):
    student = Student.query.get_or_404(id)
    departments = Department.query.all()
    semesters = Semester.query.all()
    if request.method == 'POST':
        student.first_name = request.form.get('first_name')
        student.last_name = request.form.get('last_name')
        student.dob = datetime.strptime(request.form.get('dob'), '%Y-%m-%d') if request.form.get('dob') else None
        student.gender = request.form.get('gender')
        student.phone = request.form.get('phone')
        student.address = request.form.get('address')
        student.department_id = int(request.form.get('department_id')) if request.form.get('department_id') else None
        student.semester_id = int(request.form.get('semester_id')) if request.form.get('semester_id') else None
        student.current_year = int(request.form.get('current_year', 1))
        student.status = request.form.get('status')
        db.session.commit()
        flash('Student updated successfully.', 'success')
        return redirect(url_for('admin.students'))
    return render_template('admin/edit_student.html', student=student, departments=departments, semesters=semesters)

@admin_bp.route('/delete_student/<int:id>', methods=['POST'])
@login_required
@admin_required
def delete_student(id):
    student = Student.query.get_or_404(id)
    user = User.query.get(student.user_id)
    db.session.delete(student)
    db.session.delete(user)
    db.session.commit()
    flash('Student deleted.', 'success')
    return redirect(url_for('admin.students'))

# ---------- Fee Management ----------
@admin_bp.route('/fee_management')
@login_required
@admin_required
def fee_management():
    fees = Fee.query.all()
    return render_template('admin/fee_management.html', fees=fees)

@admin_bp.route('/add_fee', methods=['GET', 'POST'])
@login_required
@admin_required
def add_fee():
    students = Student.query.all()
    semesters = Semester.query.all()
    if request.method == 'POST':
        student_id = request.form.get('student_id')
        semester_id = request.form.get('semester_id')
        total_amount = float(request.form.get('total_amount'))
        due_date = datetime.strptime(request.form.get('due_date'), '%Y-%m-%d')
        fee = Fee(
            student_id=int(student_id),
            semester_id=int(semester_id),
            total_amount=total_amount,
            due_date=due_date,
            status='unpaid'
        )
        db.session.add(fee)
        db.session.commit()
        flash('Fee assigned.', 'success')
        return redirect(url_for('admin.fee_management'))
    return render_template('admin/add_fee.html', students=students, semesters=semesters)

@admin_bp.route('/edit_fee/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_fee(id):
    fee = Fee.query.get_or_404(id)
    students = Student.query.all()
    semesters = Semester.query.all()
    if request.method == 'POST':
        fee.total_amount = float(request.form.get('total_amount'))
        fee.due_date = datetime.strptime(request.form.get('due_date'), '%Y-%m-%d')
        fee.fine_amount = float(request.form.get('fine_amount', 0))
        db.session.commit()
        flash('Fee updated.', 'success')
        return redirect(url_for('admin.fee_management'))
    return render_template('admin/edit_fee.html', fee=fee, students=students, semesters=semesters)

# ---------- Scholarship Management ----------
@admin_bp.route('/scholarship_management')
@login_required
@admin_required
def scholarship_management():
    scholarships = Scholarship.query.all()
    return render_template('admin/scholarship_management.html', scholarships=scholarships)

@admin_bp.route('/add_scholarship', methods=['GET', 'POST'])
@login_required
@admin_required
def add_scholarship():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        amount = float(request.form.get('amount'))
        eligibility_criteria = request.form.get('eligibility_criteria')
        deadline = datetime.strptime(request.form.get('deadline'), '%Y-%m-%d')
        is_active = 'is_active' in request.form
        scholarship = Scholarship(
            name=name,
            description=description,
            amount=amount,
            eligibility_criteria=eligibility_criteria,
            deadline=deadline,
            is_active=is_active
        )
        db.session.add(scholarship)
        db.session.commit()
        flash('Scholarship created.', 'success')
        return redirect(url_for('admin.scholarship_management'))
    return render_template('admin/add_scholarship.html')

@admin_bp.route('/edit_scholarship/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_scholarship(id):
    scholarship = Scholarship.query.get_or_404(id)
    if request.method == 'POST':
        scholarship.name = request.form.get('name')
        scholarship.description = request.form.get('description')
        scholarship.amount = float(request.form.get('amount'))
        scholarship.eligibility_criteria = request.form.get('eligibility_criteria')
        scholarship.deadline = datetime.strptime(request.form.get('deadline'), '%Y-%m-%d')
        scholarship.is_active = 'is_active' in request.form
        db.session.commit()
        flash('Scholarship updated.', 'success')
        return redirect(url_for('admin.scholarship_management'))
    return render_template('admin/edit_scholarship.html', scholarship=scholarship)

@admin_bp.route('/delete_scholarship/<int:id>', methods=['POST'])
@login_required
@admin_required
def delete_scholarship(id):
    scholarship = Scholarship.query.get_or_404(id)
    db.session.delete(scholarship)
    db.session.commit()
    flash('Scholarship deleted.', 'success')
    return redirect(url_for('admin.scholarship_management'))

# ---------- Scholarship Applications (Admin) ----------
@admin_bp.route('/scholarship_applications')
@login_required
@admin_required
def scholarship_applications():
    applications = ScholarshipApplication.query.all()
    return render_template('admin/scholarship_applications.html', applications=applications)

@admin_bp.route('/review_application/<int:id>', methods=['POST'])
@login_required
@admin_required
def review_application(id):
    app = ScholarshipApplication.query.get_or_404(id)
    action = request.form.get('action')
    if action == 'approve':
        app.status = 'approved'
    elif action == 'reject':
        app.status = 'rejected'
    db.session.commit()
    flash('Application reviewed.', 'success')
    return redirect(url_for('admin.scholarship_applications'))

# ---------- Payments ----------
@admin_bp.route('/payments')
@login_required
@admin_required
def payments():
    payments = Payment.query.all()
    return render_template('admin/payments.html', payments=payments)

# ---------- Reports ----------
@admin_bp.route('/reports')
@login_required
@admin_required
def reports():
    return render_template('admin/reports.html')

# ---------- Departments ----------
@admin_bp.route('/departments')
@login_required
@admin_required
def departments():
    depts = Department.query.all()
    return render_template('admin/departments.html', departments=depts)

@admin_bp.route('/add_department', methods=['POST'])
@login_required
@admin_required
def add_department():
    name = request.form.get('name')
    code = request.form.get('code')
    description = request.form.get('description')
    dept = Department(name=name, code=code, description=description)
    db.session.add(dept)
    db.session.commit()
    flash('Department added.', 'success')
    return redirect(url_for('admin.departments'))

@admin_bp.route('/edit_department/<int:id>', methods=['POST'])
@login_required
@admin_required
def edit_department(id):
    dept = Department.query.get_or_404(id)
    dept.name = request.form.get('name')
    dept.code = request.form.get('code')
    dept.description = request.form.get('description')
    db.session.commit()
    flash('Department updated.', 'success')
    return redirect(url_for('admin.departments'))

@admin_bp.route('/delete_department/<int:id>', methods=['POST'])
@login_required
@admin_required
def delete_department(id):
    dept = Department.query.get_or_404(id)
    db.session.delete(dept)
    db.session.commit()
    flash('Department deleted.', 'success')
    return redirect(url_for('admin.departments'))

# ---------- Profile & Settings ----------
@admin_bp.route('/profile')
@login_required
@admin_required
def profile():
    return render_template('admin/profile.html')

@admin_bp.route('/settings')
@login_required
@admin_required
def settings():
    return render_template('admin/settings.html')