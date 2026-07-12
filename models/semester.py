from extensions import db
from datetime import datetime

class Semester(db.Model):
    __tablename__ = 'semesters'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)  # e.g., "Spring 2025"
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    is_current = db.Column(db.Boolean, default=False)

    students = db.relationship('Student', backref='semester', lazy='dynamic')
    fees = db.relationship('Fee', backref='semester', lazy='dynamic')