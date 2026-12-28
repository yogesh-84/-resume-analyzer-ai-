"""Readable PDF export generated in memory, without raw resume text."""
from io import BytesIO
from html import escape
from datetime import datetime, timezone
from .matching import MatchResult

def report_pdf(result: MatchResult, advice: dict | None = None) -> bytes:
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    buffer = BytesIO()
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], textColor=colors.HexColor("#13655a"), spaceBefore=16))
    def safe(text):
        # The built-in PDF fonts have limited glyph coverage; replace unsupported characters.
        return escape(str(text).encode("cp1252", errors="replace").decode("cp1252"))
    def para(text, style="BodyText"):
        return Paragraph(safe(text), styles[style])
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=44, leftMargin=44, topMargin=42, bottomMargin=42,
                            title="Resume Skill Profile")
    story = [para("Resume Skill Profile", "Title"), para(datetime.now(timezone.utc).strftime("Generated %Y-%m-%d %H:%M UTC")),
             Spacer(1, 12), para("Keyword evidence against a selected job description", "Heading2")]
    metric = "Not available" if result.coverage is None else f"{result.coverage}%"
    table = Table([[para("Recognized in job"), para("Matched mentions"), para("Coverage")],
                   [para(str(len(result.required))), para(str(len(result.matched))), para(metric)]], colWidths=[165, 165, 165])
    table.setStyle(TableStyle([("BACKGROUND", (0,0),(-1,0),colors.HexColor("#e2f2ee")), ("BOTTOMPADDING",(0,0),(-1,-1),12),
                               ("TOPPADDING",(0,0),(-1,-1),10),("VALIGN",(0,0),(-1,-1),"TOP")]))
    story.append(table)
    for heading, values in [("Matched skills", result.matched), ("Not mentioned / verify", result.missing), ("Other recognized resume skills", result.additional)]:
        story.extend([para(heading, "Section"), para(", ".join(values) or "None recognized")])
    if advice:
        story.extend([para("Optional AI coaching", "Section"), para(advice["summary"])])
        for heading,key in [("Next steps","next_steps"),("Project ideas","project_ideas"),("Resume tips","resume_tips")]:
            story.append(para(heading,"Heading3"))
            for i,item in enumerate(advice[key],1):
                story.append(para(f"{i}. {item}"))
    story.extend([Spacer(1, 15), para("This is keyword overlap, not a hiring score, qualification verification or prediction. Review the source documents and manually verify missing skills. The report does not include raw resume or job-description text.")])
    doc.build(story)
    return buffer.getvalue()
