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
    "/home/workdir/artifacts/Seek_Harder_Launch_Pack/Passive_Revenue_Product_Ideas.pdf",
    pagesize=A4,
    rightMargin=1.5*cm, leftMargin=1.5*cm,
    topMargin=1.8*cm, bottomMargin=1.8*cm
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=20, textColor=DARK_EARTH, spaceAfter=8, alignment=TA_CENTER, fontName='Helvetica-Bold')
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'], fontSize=11, textColor=WARM_GREEN, spaceBefore=10, spaceAfter=4, fontName='Helvetica-Bold')
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=8.5, textColor=DARK_EARTH, spaceAfter=4, alignment=TA_JUSTIFY, leading=11)
idea_style = ParagraphStyle('IdeaStyle', parent=styles['Normal'], fontSize=8, textColor=DARK_EARTH, leftIndent=8, spaceAfter=3, leading=10)

story = []

story.append(Paragraph("SEEK HARDER", title_style))
story.append(Paragraph("Passive Revenue Product Ideas 2026–2028", ParagraphStyle('Subtitle', parent=styles['Normal'], fontSize=10, textColor=GOLD, alignment=TA_CENTER, spaceAfter=12)))

story.append(Paragraph("Why Passive Revenue Matters", heading_style))
story.append(Paragraph(
    "Passive income protects your energy and scales your impact without more billable hours. Start small in Year 2 (after you have testimonials and a clear brand). Aim for 10–15% of revenue from passive streams by Year 3. All ideas leverage your existing expertise, 30s video, and website.",
    body_style
))

ideas = [
    ["1. High-Res Digital Prints", "$25–$85", "Sell 10–20 per month via Etsy + website. Use existing macro photos + new glowing beetle series. Low effort after initial upload."],
    ["2. DIY Specimen Observation Kits", "$45–$95", "Curated small specimens + magnifying glass + activity card. Ship from home. Partner with entomology suppliers for ethical sourcing."],
    ["3. Virtual Workshop Recordings", "$29–$49", "Record 3 core workshops (Insect Investigators, Glowing Specimens, Biodiversity Art). Sell as on-demand courses. One-time recording = ongoing sales."],
    ["4. 'Specimen Club' Monthly Membership", "$12–$18/month", "Digital: monthly high-res photo + science fact + art prompt + exclusive video. Build community + recurring revenue. Use Stripe or Patreon."],
    ["5. 'Insect Worlds' Art Book (Digital + Print-on-Demand)", "$35–$65", "Compile 2 years of work + stories into a 60-page book. Sell via Blurb or Amazon KDP. Passive after creation."],
    ["6. Corporate Team-Building Kits (Digital Download)", "$150–$350", "Self-guided 90-min activity for teams (specimens + prompts + Zoom guide). High margin, low delivery cost."],
    ["7. 'Glowing Specimens' Limited-Edition NFTs or Digital Collectibles", "$50–$250", "10–20 unique glowing beetle artworks as NFTs (or simple digital downloads). Use existing art + new pieces. Low ongoing effort."],
    ["8. Educator Resource Packs (Schools/Libraries)", "$75–$150", "Full lesson plans + specimen photos + worksheets + video links. Aligned to Australian Curriculum. Sell via Teachers Pay Teachers or your site."]
]

table = Table(ideas, colWidths=[5*cm, 2.5*cm, 7.5*cm])
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), WARM_GREEN),
    ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#ffffff')),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ('FONTSIZE', (0, 0), (-1, 0), 8),
    ('FONTSIZE', (0, 1), (-1, -1), 7.5),
    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ('TOPPADDING', (0, 0), (-1, -1), 4),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ('BACKGROUND', (0, 1), (-1, -1), LIGHT_BG),
    ('GRID', (0, 0), (-1, -1), 0.5, HexColor('#d0d0c8')),
]))
story.append(table)

story.append(Spacer(1, 8))
story.append(Paragraph("Launch Plan (Low Effort)", heading_style))
story.append(Paragraph("• Month 1–2: Choose 2–3 ideas (start with Digital Prints + Virtual Workshop Recording). Create once, sell forever.", body_style))
story.append(Paragraph("• Month 3: Set up simple shop page on your Netlify site or Etsy. Use existing 30s video as sales page hero.", body_style))
story.append(Paragraph("• Ongoing: Promote via Instagram 'Specimen of the Week' posts + email newsletter (build list to 500+).", body_style))
story.append(Paragraph("• Year 2 Goal: $8k–$15k passive revenue with <5 hours/month maintenance.", body_style))

story.append(Spacer(1, 8))
story.append(Paragraph("This is how you turn 20+ years of expertise into income that works while you create. Start small. Scale what works.", body_style))

story.append(Spacer(1, 10))
story.append(Paragraph("Seek Harder • April 2026 • Dark Earth • Warm Green • Gold • Science + Scalability", ParagraphStyle('Footer', parent=styles['Normal'], fontSize=7.5, textColor=HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Passive Revenue Product Ideas PDF created successfully!")