class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Bill:
    def __init__(self, customer_name, items_ordered):
        self.customer_name = customer_name
        self.items_ordered = items_ordered  # List of (MenuItem, quantity) tuples
        self.subtotal = 0
        self.tax = 0
        self.total = 0

    def calculate_totals(self, tax_rate=0.08):
        self.subtotal = sum(item.price * quantity for item, quantity in self.items_ordered)
        self.tax = self.subtotal * tax_rate
        self.total = self.subtotal + self.tax

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib import colors
import datetime

def generate_bill_pdf(bill, filename="restaurant_bill.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Header
    story.append(Paragraph("<b>Hayat Place</b>", styles['Title']))
    story.append(Paragraph("123 Sheetal Chowk,Bharuch,Gujarat", styles['BodyText']))
    story.append(Paragraph("Phone: (123) 456-7890", styles['Normal']))
    story.append(Spacer(1, 0.2 * inch))

    story.append(Paragraph(f"<b>Bill Date:</b> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
    story.append(Paragraph(f"<b>Customer Name:</b> {bill.customer_name}", styles['Italic']))
    story.append(Spacer(1, 0.4 * inch))

    # Items Table
    data = [['Item', 'Quantity', 'Price', 'Amount']]
    for item, quantity in bill.items_ordered:
        data.append([item.name, str(quantity), f"${item.price:.2f}", f"${item.price * quantity:.2f}"])

    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(table)
    story.append(Spacer(1, 0.4 * inch))

    # Summary
    story.append(Paragraph(f"<b>Subtotal:</b> ${bill.subtotal:.2f}", styles['Normal']))
    story.append(Paragraph(f"<b>Tax:</b> ${bill.tax:.2f}", styles['Normal']))
    story.append(Paragraph(f"<b>Total:</b> ${bill.total:.2f}", styles['h2']))
    story.append(Spacer(1, 0.4 * inch))

    # Footer
    story.append(Paragraph("<i>Thank you for your business!</i>", styles['Normal']))
    story.append(Paragraph("Visit us at www.restaurant.com", styles['Normal']))

    doc.build(story)
    print(f"Bill generated successfully: {filename}")


