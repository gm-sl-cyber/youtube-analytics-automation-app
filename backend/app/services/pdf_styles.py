from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor

def get_styles():
    s = getSampleStyleSheet()

    # ✅ Custom prefixed styles ONLY
    s.add(ParagraphStyle(
        name="YTTitle",
        fontSize=26,
        textColor=HexColor("#e60000"),
        spaceAfter=24
    ))

    s.add(ParagraphStyle(
        name="YTSection",
        fontSize=18,
        textColor=HexColor("#111827"),
        spaceBefore=20,
        spaceAfter=12
    ))

    s.add(ParagraphStyle(
        name="YTBody",
        fontSize=11,
        leading=15,
        textColor=HexColor("#374151")
    ))

    s.add(ParagraphStyle(
        name="YTBullet",
        fontSize=11,
        leading=14,
        leftIndent=16,
        bulletIndent=6
    ))

    return s
