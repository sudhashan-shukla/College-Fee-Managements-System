from extensions import db
from datetime import datetime

class Payment(db.Model):
    __tablename__ = 'payments'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    fee_id = db.Column(db.Integer, db.ForeignKey('fees.id'), nullable=False)
    amount = db.Column(db.Numeric(10,2), nullable=False)
    payment_date = db.Column(db.DateTime, default=datetime.utcnow)
    method = db.Column(db.String(50), nullable=False)  # cash, card, online
    transaction_id = db.Column(db.String(100), unique=True)
    receipt_path = db.Column(db.String(200))
    status = db.Column(db.String(20), default='completed')  # pending, completed, failed
    remarks = db.Column(db.Text)