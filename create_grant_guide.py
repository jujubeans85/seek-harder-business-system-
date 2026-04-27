from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, ListFlowable, ListItem
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Brand Colors
DARK_EARTH = HexColor('#1a2521')
WARM_GREEN = HexColor('#2d5a4a')
GOLD = HexColor('#d4af37')
LIGHT_BG = HexColor('#f8f6f0')

# Create PDF
doc = SimpleDocTemplate(
    "/home/workdir/artifacts/Seek_Harder_Launch_Pack/Grant_Application_Strategy_Guide.pdf",
    pagesize=A4,
    rightMargin=1.5*cm,
    leftMargin=1.5*cm,
    topMargin=2*cm,
    bottomMargin=2*cm
)

styles = getSampleStyleSheet()

# Custom Styles
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Heading1'],
    fontSize=24,
    textColor=DARK_EARTH,
    spaceAfter=20,
    alignment=TA_CENTER,
    fontName='Helvetica-Bold'
)

heading_style = ParagraphStyle(
    'CustomHeading',
    parent=styles['Heading2'],
    fontSize=14,
    textColor=WARM_GREEN,
    spaceBefore=15,
    spaceAfter=8,
    fontName='Helvetica-Bold'
)

body_style = ParagraphStyle(
    'CustomBody',
    parent=styles['Normal'],
    fontSize=10,
    textColor=DARK_EARTH,
    spaceAfter=8,
    alignment=TA_JUSTIFY,
    leading=14
)

bullet_style = ParagraphStyle(
    'BulletStyle',
    parent=styles['Normal'],
    fontSize=10,
    textColor=DARK_EARTH,
    leftIndent=20,
    spaceAfter=4,
    leading=13
)

story = []

# Title
story.append(Paragraph("SEEK HARDER", title_style))
story.append(Paragraph("Grant Application Strategy Guide 2026–2027", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=14, textColor=GOLD, alignment=TA_CENTER, spaceAfter=30)))

# Intro
story.append(Paragraph("Why Grants Matter for You", heading_style))
story.append(Paragraph(
    "Grants are your secret weapon. They de-risk pilots, build your portfolio, and create credibility — all while paying you to do the work you love. Aim for 15–25% of your revenue from grants in the first two years. This guide makes it simple and low-stress.",
    body_style
))

# Key Programs Table
story.append(Paragraph("Priority Grant Opportunities (2026–2027)", heading_style))

table_data = [
    ['Program', 'Amount', 'Focus', 'Next Deadline'],
    ['Festivals Australia\n(Round 23)', '$5k–$50k+', 'Regional activations,\ncommunity engagement', 'Opens Sept 2026\n(for Feb 2027)'],
    ['Creative Australia\nArts Projects', '$10k–$50k', 'New work, workshops,\nprofessional development', 'Multiple rounds\n(check creative.gov.au)'],
    ['Create NSW\nCreative Nations', '$10k–$75k', 'New work, regional,\nprofessional development', 'Rolling / Quarterly'],
    ['Local Council Arts Grants\n(e.g. Manningham, etc.)', '$3k–$20k', 'Community-led projects,\nlocal impact', 'Annual rounds\n(target 3–5 councils)'],
    ['Regional Arts Fund', '$5k–$30k', 'Regional presentations,\ncapacity building', 'EOIs ~Apr 2026\n(ongoing)']
]

table = Table(table_data, colWidths=[3.5*cm, 2.5*cm, 4.5*cm, 4*cm])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), WARM_GREEN),
    ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 9),
    ('FONTSIZE', (0, 1), (-1, -1), 8),
    ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
    ('TOPPADDING', (0, 0), (-1, -1), 6),
    ('BACKGROUND', (0, 1), (-1, -1), LIGHT_BG),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#d0d0c8')),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
]))
story.append(table)
story.append(Spacer(1, 15))

# Success Strategy
story.append(Paragraph("7-Step Grant Success System (Low Effort, High Win Rate)", heading_style))
story.append(Paragraph("1. <b>Build a 'Grant-Ready' Folder</b> once (CV, 10 high-res images, 30s video, budget template, insurance cert, ABN). Update quarterly.", bullet_style))
story.append(Paragraph("2. <b>Subscribe to 3 alerts</b>: Creative Australia newsletter, Create NSW alerts, ArtsHub opportunities calendar.", bullet_style))
story.append(Paragraph("3. <b>Tailor every application</b> to the exact criteria (e.g. 'biodiversity education', 'regional access', 'youth participation').", bullet_style))
story.append(Paragraph("4. <b>Use your Brief → Scope → Deliver → Report</b> framework in every application — it makes you look procurement-ready.", bullet_style))
story.append(Paragraph("5. <b>Budget realistically</b>: Artist fee + materials + 15% contingency + documentation + reporting.", bullet_style))
story.append(Paragraph("6. <b>Track 4–6 applications per quarter</b>. Expect 20–30% success rate at first — treat rejections as data.", bullet_style))
story.append(Paragraph("7. <b>Leverage wins</b>: Use every funded project as social proof for bigger asks and future grants.", bullet_style))

story.append(Spacer(1, 10))
story.append(Paragraph("This Week's Action: Choose ONE program above, open the application form, and fill in the first 3 sections. Momentum beats perfection.", body_style))

# Footer
story.append(Spacer(1, 30))
story.append(Paragraph("Seek Harder • April 2026 • Dark Earth • Warm Green • Gold", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Grant Guide PDF created successfully!")