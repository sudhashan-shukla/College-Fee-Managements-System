from extensions import db
from datetime import datetime

class Fee(db.Model):
    __tablename__ = 'fees'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    semester_id = db.Column(db.Integer, db.ForeignKey('semesters.id'), nullable=False)
    total_amount = db.Column(db.Numeric(10,2), nullable=False)
    paid_amount = db.Column(db.Numeric(10,2), default=0.00)
    due_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), default='unpaid')  # unpaid, partial, paid
    fine_amount = db.Column(db.Numeric(10,2), default=0.00)
    late_fee = db.Column(db.Numeric(10,2), default=0.00)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    payments = db.relationship('Payment', backref='fee', lazy='dynamic')

    @property
    def balance(self):
        return self.total_amount - self.paid_amount