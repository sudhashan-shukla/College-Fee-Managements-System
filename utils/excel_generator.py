import io
import openpyxl

def generate_excel_report(payments):
    # Stub – return an Excel workbook in bytes
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Payments"
    ws.append(["ID", "Student", "Amount", "Date"])
    for p in payments:
        ws.append([p.id, p.student.full_name, float(p.amount), p.payment_date])
    output = io.BytesIO()
    wb.save(output)
    return output.getvalue()