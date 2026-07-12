from extensions import db
from datetime import datetime

class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    first_name = db.Column(db.String(64), nullable=False)
    last_name = db.Column(db.String(64), nullable=False)
    dob = db.Column(db.Date, nullable=True)
    gender = db.Column(db.String(10), nullable=True)
    phone = db.Column(db.String(20), nullable=True)
    address = db.Column(db.Text, nullable=True)
    enrollment_date = db.Column(db.Date, default=datetime.utcnow)
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'))
    semester_id = db.Column(db.Integer, db.ForeignKey('semesters.id'))
    current_year = db.Column(db.Integer, default=1)
    status = db.Column(db.String(20), default='active')  # active, graduated, suspended

    # Relationships
    fees = db.relationship('Fee', backref='student', lazy='dynamic')
    payments = db.relationship('Payment', backref='student', lazy='dynamic')
    scholarship_applications = db.relationship('ScholarshipApplication', backref='student', lazy='dynamic')

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"