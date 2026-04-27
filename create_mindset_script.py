from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

DARK_EARTH = HexColor('#1a2521')
WARM_GREEN = HexColor('#2d5a4a')
GOLD = HexColor('#d4af37')
LIGHT_BG = HexColor('#f8f6f0')

doc = SimpleDocTemplate(
    "/home/workdir/artifacts/Seek_Harder_Launch_Pack/7_Day_Mindset_Reset_Script.pdf",
    pagesize=A4,
    rightMargin=1.5*cm, leftMargin=1.5*cm,
    topMargin=2*cm, bottomMargin=2*cm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=22, textColor=DARK_EARTH, spaceAfter=12, alignment=TA_CENTER, fontName='Helvetica-Bold')
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=12, textColor=WARM_GREEN, spaceBefore=10, spaceAfter=5, fontName='Helvetica-Bold')
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=9.5, textColor=DARK_EARTH, spaceAfter=5, alignment=TA_JUSTIFY, leading=13)
script_style = ParagraphStyle('ScriptStyle', parent=styles['Normal'], fontSize=9, textColor=DARK_EARTH, leftIndent=10, spaceAfter=4, leading=12, fontName='Helvetica-Oblique')

story = []

story.append(Paragraph("SEEK HARDER", title_style))
story.append(Paragraph("7-Day Mindset Reset Script", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=11, textColor=GOLD, alignment=TA_CENTER, spaceAfter=18)))

story.append(Paragraph("Why This Works", heading_style))
story.append(Paragraph(
    "You don't need to 'become confident.' You just need to remind your nervous system that the business side is safe and supportive of the work you already love. 8 minutes a day. Read it out loud or record it in your own voice. This is not fluff — it's nervous system regulation for artists who overthink.",
    body_style
))

days = [
    ("Day 1 – Permission to Start Small", 
     "Today I give myself permission to send one imperfect email. The work is already good. The email just opens the door. I am not my inbox. I am the person who makes nature unforgettable."),
    ("Day 2 – Evidence Over Feelings", 
     "I have 20+ years of real expertise. That is not impostor syndrome territory — that is authority. My job today is to let one person experience it. Feelings are weather. Expertise is the landscape."),
    ("Day 3 – The First $5k is the Hardest", 
     "The first paid project is always the scariest. After that, the system works. I am allowed to price my work properly. NAVA rates exist for a reason. I am not asking for favours — I am offering rare value."),
    ("Day 4 – Rejection is Data, Not Verdict", 
     "Every 'no' teaches me something. Every 'yes' is proof the model works. I track both. I celebrate both. I keep going. My worth is not up for review by strangers."),
    ("Day 5 – Systems Protect My Energy", 
     "The checklists, templates, and trackers exist so I don't have to reinvent the wheel every time. Using them is not 'selling out' — it is protecting the energy I need for the work that matters."),
    ("Day 6 – I Am Allowed to Be Seen", 
     "The 30-second video, the website, the pitches — they are not bragging. They are invitations. People are waiting for exactly what I make. I am allowed to let them find me."),
    ("Day 7 – Rest is Productive", 
     "Today I rest without guilt. The business runs better when I am rested. My creativity is the engine. Everything else is maintenance. I am allowed to stop and still be successful.")
]

for day_title, script in days:
    story.append(Paragraph(day_title, heading_style))
    story.append(Paragraph(script, script_style))
    story.append(Spacer(1, 4))

story.append(Spacer(1, 10))
story.append(Paragraph("How to Use: Record yourself reading this in a calm voice (phone voice memo is fine). Listen every morning for 7 days. Then use it as needed. You are not broken. You are building.", body_style))

story.append(Spacer(1, 15))
story.append(Paragraph("Seek Harder • April 2026 • Dark Earth • Warm Green • Gold", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Mindset Script PDF created successfully!")