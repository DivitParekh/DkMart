from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import smtplib
from email.message import EmailMessage
import os


font_path = os.path.join(os.path.dirname(r"E:\IT College\PROGRAMMING IN PYHTON(PRP)\Mini Project\dejavu-sans-ttf-2.37\ttf\DejaVuSans.ttf"), 'DejaVuSans.ttf')
pdfmetrics.registerFont(TTFont('DejaVuSans', font_path))

def generate_pdf_bill(user_id, user_details, products, total_amount):
    # user_details is expected as a dictionary: {'name': ..., 'address': ..., 'phone': ...}
    file_path = f"Invocie.pdf"
    c = canvas.Canvas(file_path, pagesize=letter)
    width, height = letter

    c.setFont("DejaVuSans", 16)
    c.drawString(200, height - 50, "DK-Mart Invoice")

    y = height - 100
    c.setFont("DejaVuSans", 12)
    c.drawString(50, y, f"User ID: {user_id}")
    y -= 20
    if user_details:
        c.drawString(50, y, f"Name: {user_details.get('name', '')}")
        y -= 20
        c.drawString(50, y, f"Phone: {user_details.get('phone', '')}")
        y -= 20
        c.drawString(50, y, f"Address: {user_details.get('address', '')}")
        y -= 30

    c.drawString(50, y, "Items Purchased:")
    y -= 20

    for item in products:
        pname, price, qty = item
        line = f"- {pname} (₹{price:.2f} x {qty}) = ₹{price * qty:.2f}"
        c.drawString(60, y, line)
        y -= 20

    y -= 10
    c.setFont("DejaVuSans", 12)
    c.drawString(50, y, f"Total Amount Paid: ₹{total_amount:.2f}")

    c.save()
    return file_path


def send_email_with_pdf(user_email, pdf_path):
    msg = EmailMessage()
    msg['Subject'] = 'Your DK-Mart Purchase Invoice'
    msg['From'] = 'your_email@gmail.com'
    msg['To'] = user_email
    msg.set_content("Thanks for shopping with DK-Mart! Please find your invoice attached.")

    with open(pdf_path, 'rb') as f:
        file_data = f.read()
        msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=os.path.basename(pdf_path))

    with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
        smtp.starttls()
        smtp.login('noreply.dkmart@gmail.com', 'aqba uzye lhtz xggs')  # use app password here
        smtp.send_message(msg)
