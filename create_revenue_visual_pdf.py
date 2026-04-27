from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

DARK_EARTH = HexColor('#1a2521')
WARM_GREEN = HexColor('#2d5a4a')
GOLD = HexColor('#d4af37')
LIGHT_BG = HexColor('#f8f6f0')

doc = SimpleDocTemplate(
    "/home/workdir/artifacts/Seek_Harder_Launch_Pack/Revenue_Forecast_Visual_One_Pager.pdf",
    pagesize=A4,
    rightMargin=1.5*cm, leftMargin=1.5*cm,
    topMargin=1.5*cm, bottomMargin=1.5*cm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=18, textColor=DARK_EARTH, spaceAfter=6, alignment=TA_CENTER, fontName='Helvetica-Bold')
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=8, textColor=DARK_EARTH, spaceAfter=4, alignment=TA_CENTER, leading=10)

story = []

story.append(Paragraph("SEEK HARDER", title_style))
story.append(Paragraph("3-Year Revenue Forecast at a Glance", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=10, textColor=GOLD, alignment=TA_CENTER, spaceAfter=10)))

# Big numbers
big_numbers = [
    ['Year 1 (2026)', 'Year 2 (2027)', 'Year 3 (2028)'],
    ['$52k – $110k', '$92k – $180k', '$130k – $240k'],
    ['Break-even by Month 6–9', 'First $100k year', 'Sustainable 25–30 hrs/week']
]

table = Table(big_numbers, colWidths=[5*cm, 5*cm, 5*cm])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), WARM_GREEN),
    ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 9),
    ('FONTSIZE', (0, 1), (-1, 1), 14),
    ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),
    ('TEXTCOLOR', (0, 1), (-1, 1), GOLD),
    ('FONTSIZE', (0, 2), (-1, 2), 7),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('TOPPADDING', (0, 0), (-1, -1), 8),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ('BACKGROUND', (0, 1), (-1, 1), LIGHT_BG),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#d0d0c8')),
]))
story.append(table)

story.append(Spacer(1, 8))
story.append(Paragraph("Revenue Streams Breakdown (Year 3 Target)", body_style))

streams = [
    ['Commissions', '35%', '$55k–$90k'],
    ['Workshops', '30%', '$22k–$40k'],
    ['Festival Activations', '25%', '$35k–$75k'],
    ['Grants + Passive Products', '10%', '$18k–$35k']
]

stream_table = Table(streams, colWidths=[5*cm, 2*cm, 5*cm])
stream_table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, -1), LIGHT_BG),
    ('FONTSIZE', (0, 0), (-1, -1), 8),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('TOPPADDING', (0, 0), (-1, -1), 4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#d0d0c8')),
]))
story.append(stream_table)

story.append(Spacer(1, 6))
story.append(Paragraph("Key Milestones: Insurance live by Week 2 • First paid project by Month 2 • $25k–$40k by Month 9 • 3+ recurring clients by end Year 1", body_style))

story.append(Spacer(1, 6))
story.append(Paragraph("This is not a dream. This is a documented, conservative-to-stretch forecast based on NAVA rates, real grant pools, and your existing assets. You already have everything you need to hit the lower end. The upper end is execution + momentum.", body_style))

story.append(Spacer(1, 8))
story.append(Paragraph("Seek Harder • April 2026 • Dark Earth • Warm Green • Gold • Science + Scalability", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=7, textColor=HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Revenue Visual PDF created successfully!")