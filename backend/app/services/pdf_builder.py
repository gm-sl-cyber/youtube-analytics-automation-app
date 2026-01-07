from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Table,
    Spacer,
    Image
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor

from app.services.chart_engine import (
    generate_core_kpi_chart,
    generate_age_distribution_pie
)

# -------------------------
# Helpers
# -------------------------
def pct_change(prev, curr):
    if prev in (None, 0):
        return "—"
    change = ((curr - prev) / prev) * 100
    arrow = "▲" if change > 0 else "▼"
    return f"{arrow} {abs(change):.1f}%"


# -------------------------
# PDF BUILDER
# -------------------------
def generate_pdf(path: str, prev: dict, curr: dict, ai: dict):

    doc = SimpleDocTemplate(
        path,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="YT_Title",
        fontSize=24,
        textColor=HexColor("#e60000"),
        spaceAfter=20
    ))

    styles.add(ParagraphStyle(
        name="YT_Section",
        fontSize=16,
        spaceBefore=20,
        spaceAfter=10
    ))

    styles.add(ParagraphStyle(
        name="YT_Body",
        fontSize=11,
        leading=15
    ))

    styles.add(ParagraphStyle(
        name="YT_Bullet",
        fontSize=11,
        leftIndent=14,
        leading=14
    ))

    elements = []

    # ==================================================
    # COVER
    # ==================================================
    elements.append(Paragraph("YouTube Monthly Performance Report", styles["YT_Title"]))
    elements.append(Paragraph(f"{prev.get('month')} → {curr.get('month')}", styles["YT_Body"]))
    elements.append(Spacer(1, 20))

    # ==================================================
    # EXECUTIVE SUMMARY
    # ==================================================
    elements.append(Paragraph("Executive Summary", styles["YT_Section"]))
    elements.append(Paragraph(ai.get("summary", "No summary available."), styles["YT_Body"]))

    # ==================================================
    # CORE KPI COMPARISON
    # ==================================================
    pk = prev.get("kpis", {})
    ck = curr.get("kpis", {})

    kpi_table = [
        ["Metric", prev.get("month"), curr.get("month"), "Change"],
        ["Views", pk.get("views", 0), ck.get("views", 0), pct_change(pk.get("views", 0), ck.get("views", 0))],
        ["Watch Time", pk.get("watch_time", 0), ck.get("watch_time", 0), pct_change(pk.get("watch_time", 0), ck.get("watch_time", 0))],
        ["Subscribers", pk.get("subscribers", 0), ck.get("subscribers", 0), pct_change(pk.get("subscribers", 0), ck.get("subscribers", 0))],
        ["CTR (%)", pk.get("ctr", 0), ck.get("ctr", 0), pct_change(pk.get("ctr", 0), ck.get("ctr", 0))],
    ]

    elements.append(Paragraph("Core KPI Comparison", styles["YT_Section"]))
    elements.append(Table(kpi_table, colWidths=[140, 100, 100, 100], style=[
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#d1d5db")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f3f4f6")),
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
    ]))

    chart_path = "reports/core_kpi_chart.png"
    generate_core_kpi_chart(prev, curr, chart_path)
    elements.append(Spacer(1, 14))
    elements.append(Image(chart_path, width=400, height=220))

    # ==================================================
    # CONTENT OUTPUT
    # ==================================================
    pco = prev.get("content_output", {})
    cco = curr.get("content_output", {})

    content_table = [
        ["Type", prev.get("month"), curr.get("month"), "Change"],
        ["Long Videos", pco.get("long_videos", 0), cco.get("long_videos", 0), pct_change(pco.get("long_videos", 0), cco.get("long_videos", 0))],
        ["Shorts", pco.get("shorts", 0), cco.get("shorts", 0), pct_change(pco.get("shorts", 0), cco.get("shorts", 0))],
        ["Shorts Views", pco.get("shorts_views", 0), cco.get("shorts_views", 0), pct_change(pco.get("shorts_views", 0), cco.get("shorts_views", 0))],
        ["Shorts Subscribers", pco.get("shorts_subscribers", 0), cco.get("shorts_subscribers", 0), pct_change(pco.get("shorts_subscribers", 0), cco.get("shorts_subscribers", 0))],
    ]

    elements.append(Paragraph("Content Output Comparison", styles["YT_Section"]))
    elements.append(Table(content_table, colWidths=[140, 100, 100, 100], style=[
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#d1d5db")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f3f4f6")),
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
    ]))

    # ==================================================
    # COMMUNITY
    # ==================================================
    pc = prev.get("community", {})
    cc = curr.get("community", {})

    community_table = [
        ["Metric", prev.get("month"), curr.get("month"), "Change"],
        ["Posts", pc.get("posts", 0), cc.get("posts", 0), pct_change(pc.get("posts", 0), cc.get("posts", 0))],
        ["Likes", pc.get("likes", 0), cc.get("likes", 0), pct_change(pc.get("likes", 0), cc.get("likes", 0))],
        ["Comments", pc.get("comments", 0), cc.get("comments", 0), pct_change(pc.get("comments", 0), cc.get("comments", 0))],
    ]

    elements.append(Paragraph("Community Posts Analytics", styles["YT_Section"]))
    elements.append(Table(community_table, colWidths=[140, 100, 100, 100], style=[
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#d1d5db")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f3f4f6")),
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
    ]))

    # ==================================================
    # AUDIENCE
    # ==================================================
    aud = curr.get("audience", {})

    elements.append(Paragraph("Audience Quality", styles["YT_Section"]))
    for label, key in [
        ("18–24", "age_18_24"),
        ("25–34", "age_25_34"),
        ("35–44", "age_35_44"),
        ("45+", "age_45_plus"),
    ]:
        elements.append(Paragraph(f"• {label}: {aud.get(key, 0)}%", styles["YT_Bullet"]))

    pie_path = "reports/age_distribution.png"
    generate_age_distribution_pie(aud, pie_path)
    elements.append(Spacer(1, 10))
    elements.append(Image(pie_path, width=260, height=260))

    # ==================================================
    # REVENUE
    # ==================================================
    prev_rev = sum(prev.get("revenue", {}).values())
    curr_rev = sum(curr.get("revenue", {}).values())

    elements.append(Paragraph("Revenue Analysis", styles["YT_Section"]))
    elements.append(Table([
        ["Month", "Revenue (USD)"],
        [prev.get("month"), f"${prev_rev:.2f}"],
        [curr.get("month"), f"${curr_rev:.2f}"],
    ], colWidths=[200, 200], style=[
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#d1d5db")),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#f3f4f6")),
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "CENTER"),
    ]))

    # ==================================================
    # ACTION PLAN
    # ==================================================
    elements.append(Paragraph("Action Plan", styles["YT_Section"]))
    for action in ai.get("actions", []):
        elements.append(Paragraph(f"• {action}", styles["YT_Bullet"]))

    doc.build(elements)
