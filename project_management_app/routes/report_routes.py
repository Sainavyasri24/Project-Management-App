from flask import Blueprint, send_file
import pandas as pd
from io import BytesIO
from reportlab.pdfgen import canvas
from models import Task

report_bp = Blueprint('report', __name__, url_prefix='/reports')

@report_bp.route('/export/csv')
def export_csv():
    tasks = Task.query.all()
    data = [{'Title': t.title, 'Status': t.status, 'Deadline': t.deadline} for t in tasks]
    df = pd.DataFrame(data)
    csv_data = BytesIO()
    df.to_csv(csv_data, index=False)
    csv_data.seek(0)
    return send_file(csv_data, as_attachment=True, download_name="tasks.csv")

@report_bp.route('/export/pdf')
def export_pdf():
    tasks = Task.query.all()
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)
    pdf.drawString(100, 800, "Project Task Report")
    y = 770
    for t in tasks:
        pdf.drawString(80, y, f"{t.title} - {t.status} - {t.deadline.strftime('%Y-%m-%d') if t.deadline else ''}")
        y -= 20
    pdf.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="tasks.pdf", mimetype='application/pdf')
