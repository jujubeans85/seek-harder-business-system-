from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

DARK_EARTH = HexColor('#1a2521')
WARM_GREEN = HexColor('#2d5a4a')
GOLD = HexColor('#d4af37')
LIGHT_BG = HexColor('#f8f6f0')

doc = SimpleDocTemplate(
    "/home/workdir/artifacts/Seek_Harder_Launch_Pack/Entomology_Art_Partnerships_Kit.pdf",
    pagesize=A4,
    rightMargin=1.5*cm, leftMargin=1.5*cm,
    topMargin=2*cm, bottomMargin=2*cm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=22, textColor=DARK_EARTH, spaceAfter=15, alignment=TA_CENTER, fontName='Helvetica-Bold')
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=13, textColor=WARM_GREEN, spaceBefore=12, spaceAfter=6, fontName='Helvetica-Bold')
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=9.5, textColor=DARK_EARTH, spaceAfter=6, alignment=TA_JUSTIFY, leading=13)
bullet_style = ParagraphStyle('BulletStyle', parent=styles['Normal'], fontSize=9, textColor=DARK_EARTH, leftIndent=15, spaceAfter=3, leading=12)

story = []

story.append(Paragraph("SEEK HARDER", title_style))
story.append(Paragraph("Entomology Art Partnerships Outreach Kit", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=12, textColor=GOLD, alignment=TA_CENTER, spaceAfter=20)))

story.append(Paragraph("Why Partnerships Multiply Your Impact", heading_style))
story.append(Paragraph(
    "Partnering with entomology-focused organisations gives you instant credibility, access to collections/specimens, shared audiences, and co-branded opportunities. This is low-effort, high-leverage work that positions you as the go-to applied insect artist in Australia.",
    body_style
))

story.append(Paragraph("Top 8 Target Partners (Australia 2026)", heading_style))

partners = [
    ['Partner', 'Why Perfect for You', 'Outreach Angle'],
    ['Australian Museum\n(Insect Collection)', 'World-class specimens, education programs, public reach', 'Co-branded "Insect Worlds" pop-up + school holiday workshops'],
    ['Entomology Art Australia', 'Marketplace + community of insect artists', 'Featured artist profile + joint "Specimen Club" digital series'],
    ['NatureArt Lab', 'Established nature art org with tours & shop', 'Co-delivered regional activations or referral partnership'],
    ['Australian Museum\nor similar (Sydney/Melbourne)', 'Public programs, biodiversity focus', 'Tactile installation + workshop series during Science Week'],
    ['Landcare / Bushcare NSW', 'Community engagement, biodiversity education', 'Citizen science + art activations in national parks'],
    ['Zoos Victoria / Taronga', 'Family audiences, conservation messaging', 'Roaming insect demos + "Meet the Beetles" family days'],
    ['Regional Arts NSW\n+ Local Galleries', 'Regional reach, exhibition opportunities', 'Touring "Glowing Specimens" exhibition + workshops'],
    ['University Entomology Depts\n(e.g. UNSW, Macquarie)', 'Research credibility, student engagement', 'Guest lectures + collaborative student-artist projects']
]

table = Table(partners, colWidths=[4*cm, 5.5*cm, 5.5*cm])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), WARM_GREEN),
    ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 8),
    ('FONTSIZE', (0, 1), (-1, -1), 7.5),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('TOPPADDING', (0, 0), (-1, -1), 5),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ('BACKGROUND', (0, 1), (-1, -1), LIGHT_BG),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#d0d0c8')),
]))
story.append(table)
story.append(Spacer(1, 10))

story.append(Paragraph("Ready-to-Send Partnership Email Template", heading_style))
story.append(Paragraph(
    "<b>Subject:</b> Collaboration idea: Insect art activation at [Partner Name] 2026<br/><br/>"
    "Hi [Name],<br/><br/>"
    "I loved [specific recent program/exhibition at their organisation]. It made me wonder if we could collaborate on something with real biological depth and public engagement.<br/><br/>"
    "I'm James Buckland (Seek Harder). I combine 20+ years of insect-industry experience with public art and education to create activations that are both beautiful and genuinely educational.<br/><br/>"
    "<b>Possible collaboration:</b><br/>"
    "• Pop-up glowing insect installation + daily workshops<br/>"
    "• School holiday program using your collection<br/>"
    "• 'Specimen of the Month' digital series for your audience<br/><br/>"
    "I handle creative delivery, insurance, and reporting. You provide the venue/promotion. Happy to send a short proposal or meet for coffee.<br/><br/>"
    "James Buckland | +61 402 676 107 | @seek_harder",
    body_style
))

story.append(Spacer(1, 8))
story.append(Paragraph("This Week's Action: Pick TWO partners from the list above. Send the email template (customised with one specific detail from their recent work). One reply could lead to a $8k–$20k co-branded project.", body_style))

story.append(Spacer(1, 20))
story.append(Paragraph("Seek Harder • April 2026 • Dark Earth • Warm Green • Gold", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Partnerships Kit PDF created successfully!")