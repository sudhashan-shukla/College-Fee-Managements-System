from flask import Blueprint, render_template, send_file, request, flash, redirect, url_for
from flask_login import login_required
from extensions import db
from models.payment import Payment
from utils.helper import admin_required
from utils.pdf_generator import generate_fee_report_pdf
from utils.excel_generator import generate_excel_report
from datetime import datetime
import io

report_bp = Blueprint('report', __name__)

@report_bp.route('/fee_report')
@login_required
@admin_required
def fee_report():
    report_type = request.args.get('type', 'pdf')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')

    query = Payment.query
    if start_date:
        try:
            start = datetime.strptime(start_date, '%Y-%m-%d')
            query = query.filter(Payment.payment_date >= start)
        except ValueError:
            flash('Invalid start date. Use YYYY-MM-DD.', 'danger')
            return redirect(url_for('admin.reports'))

    if end_date:
        try:
            end = datetime.strptime(end_date, '%Y-%m-%d')
            query = query.filter(Payment.payment_date <= end)
        except ValueError:
            flash('Invalid end date. Use YYYY-MM-DD.', 'danger')
            return redirect(url_for('admin.reports'))

    payments = query.all()

    if report_type == 'pdf':
        try:
            pdf_bytes = generate_fee_report_pdf(payments)
            return send_file(
                io.BytesIO(pdf_bytes),
                as_attachment=True,
                download_name=f'fee_report_{datetime.now().strftime("%Y%m%d_%H%M")}.pdf',
                mimetype='application/pdf'
            )
        except Exception as e:
            flash(f'PDF generation failed: {str(e)}', 'danger')
            return redirect(url_for('admin.reports'))
    else:
        try:
            excel_bytes = generate_excel_report(payments)
            return send_file(
                io.BytesIO(excel_bytes),
                as_attachment=True,
                download_name=f'fee_report_{datetime.now().strftime("%Y%m%d_%H%M")}.xlsx',
                mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
        except Exception as e:
            flash(f'Excel generation failed: {str(e)}', 'danger')
            return redirect(url_for('admin.reports'))