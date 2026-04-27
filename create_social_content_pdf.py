from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

DARK_EARTH = HexColor('#1a2521')
WARM_GREEN = HexColor('#2d5a4a')
GOLD = HexColor('#d4af37')
LIGHT_BG = HexColor('#f8f6f0')
ACCENT = HexColor('#e8f0e8')

doc = SimpleDocTemplate(
    "/home/workdir/artifacts/Seek_Harder_Launch_Pack/Social_Media_Content_Batch_30_Days.pdf",
    pagesize=A4,
    rightMargin=1.5*cm, leftMargin=1.5*cm,
    topMargin=1.8*cm, bottomMargin=1.8*cm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=20, textColor=DARK_EARTH, spaceAfter=8, alignment=TA_CENTER, fontName='Helvetica-Bold')
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=11, textColor=WARM_GREEN, spaceBefore=10, spaceAfter=4, fontName='Helvetica-Bold')
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=8.5, textColor=DARK_EARTH, spaceAfter=4, alignment=TA_JUSTIFY, leading=11)
post_style = ParagraphStyle('PostStyle', parent=styles['Normal'], fontSize=8, textColor=DARK_EARTH, leftIndent=8, spaceAfter=3, leading=10, backColor=ACCENT, borderPadding=4)

story = []

story.append(Paragraph("SEEK HARDER", title_style))
story.append(Paragraph("30-Day Social Media Content Batch • April–May 2026", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=10, textColor=GOLD, alignment=TA_CENTER, spaceAfter=12)))

story.append(Paragraph("How to Use This Batch", heading_style))
story.append(Paragraph(
    "Copy-paste ready. Mix of process, behind-the-scenes, science facts, fun specimens, testimonials, and calls-to-action. Post 3–5x per week on Instagram + LinkedIn. Use Stories for live activations. Science angle = credibility. Fun = shareability. Dark earth + warm green visuals = brand consistency.",
    body_style
))

# Week 1
story.append(Paragraph("Week 1: Hook + Credibility (Science + Wonder)", heading_style))
posts_w1 = [
    "Day 1 (Mon): Macro of glowing beetle wing + caption: '20+ years in the insect world and this still stops me in my tracks. Real biology. Real wonder. No moodboards.' #InsectArt #ScienceMeetsArt",
    "Day 2 (Tue): Behind-the-scenes hands crafting + 'This is what 20 years of field work looks like when it becomes art. Ethical sourcing only. Always.'",
    "Day 3 (Wed): Fun fact carousel: 'Did you know some beetles can glow? (Bioluminescence + art = magic)' + link to 30s video",
    "Day 4 (Thu): Workshop photo with kids + 'Age 7–70. Same reaction. Hands dirty. Brains awake. Curriculum-linked.'",
    "Day 5 (Fri): Specimen of the Week (Stag beetle close-up) + 'This one has been in my collection for 12 years. Still teaches me something new every time I look at it.'",
]
for p in posts_w1:
    story.append(Paragraph(p, post_style))

# Week 2
story.append(Paragraph("Week 2: Process + Behind the Scenes", heading_style))
posts_w2 = [
    "Day 8 (Mon): Time-lapse of installation build + 'From sketch to glowing reality in 48 hours. This is the Brief → Scope → Deliver process councils love.'",
    "Day 9 (Tue): 'The moment a 9-year-old realises beetles have 6 legs and still looks amazed. This is why I do it.'",
    "Day 10 (Wed): Grant win teaser + 'One line in a grant application changed everything. Full story in bio link.'",
    "Day 11 (Thu): Roaming demo at festival + 'Zero dead air. 3 roaming moments per hour. Families actually stop and stay.'",
    "Day 12 (Fri): 'Specimen of the Week' – Rainbow stag beetle + science fact about structural colour",
]
for p in posts_w2:
    story.append(Paragraph(p, post_style))

# Week 3
story.append(Paragraph("Week 3: Social Proof + Testimonials", heading_style))
posts_w3 = [
    "Day 15 (Mon): Client quote graphic + '“James made our school holiday program the highlight of the term.” – Library Coordinator, [Council]'",
    "Day 16 (Tue): Festival organiser quote + '“The most photo-worthy activation we’ve had in years. Book him early.”'",
    "Day 17 (Wed): Before/after activation space + 'From empty foyer to conversation starter in one afternoon.'",
    "Day 18 (Thu): 'If you’re a council arts officer, festival programmer, or school coordinator — this 30-second video is for you.' + video link",
    "Day 19 (Fri): Specimen of the Week + 'This one glows under UV. Nature’s own light show. I just give it a stage.'",
]
for p in posts_w3:
    story.append(Paragraph(p, post_style))

# Week 4
story.append(Paragraph("Week 4: Calls-to-Action + Future Tease", heading_style))
posts_w4 = [
    "Day 22 (Mon): 'Term 3 & 4 2026 bookings now open for schools & libraries. Max 25 students. Zero teacher prep. Link in bio.'",
    "Day 23 (Tue): Partnership tease + 'Big news coming with [Partner Name] — stay tuned.'",
    "Day 24 (Wed): 'What would you like to see next? Glowing installation? Virtual workshop? Specimen Club membership? Comment below.'",
    "Day 25 (Thu): '30-second video that explains everything I do. Share with someone who needs this in their program.' + video link",
    "Day 26 (Fri): 'Specimen of the Week' finale + 'This one started it all. 20 years later and I’m still obsessed. Thank you for following the journey.'",
]
for p in posts_w4:
    story.append(Paragraph(p, post_style))

story.append(Spacer(1, 8))
story.append(Paragraph("Pro Tips for Maximum Reach", heading_style))
story.append(Paragraph("• Use 3–5 relevant hashtags: #InsectArt #ScienceArt #PublicArt #STEM #NatureEducation #FestivalActivation", body_style))
story.append(Paragraph("• Post Stories daily during live events (behind-the-scenes, attendee reactions, Q&A)", body_style))
story.append(Paragraph("• Tag partners, councils, schools, and @entomologyartaustralia when relevant", body_style))
story.append(Paragraph("• Boost top-performing posts ($10–20/day) to 'council arts officer' and 'festival programmer' audiences", body_style))
story.append(Paragraph("• End every post with a soft CTA: 'DM for 2026/27 bookings' or 'Link in bio for the 30s video'", body_style))

story.append(Spacer(1, 10))
story.append(Paragraph("This batch = 25 ready-to-post ideas. Science credibility + fun shareability + clear calls-to-action. Use it. Tweak it. Make it yours.", body_style))

story.append(Spacer(1, 12))
story.append(Paragraph("Seek Harder • April 2026 • Dark Earth • Warm Green • Gold • Science + Wonder", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=7.5, textColor=HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Social Media Content Batch PDF created successfully!")