from extensions import db
from datetime import datetime

class ScholarshipApplication(db.Model):
    __tablename__ = 'scholarship_applications'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    scholarship_id = db.Column(db.Integer, db.ForeignKey('scholarships.id'), nullable=False)
    application_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    documents = db.Column(db.String(200))  # path to uploaded file
    remarks = db.Column(db.Text)