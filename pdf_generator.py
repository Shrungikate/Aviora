from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from xml.sax.saxutils import escape


def create_pdf(title, content, output_file):

    document = SimpleDocTemplate(
        output_file,
        pagesize=A4,
        rightMargin=0.7 * inch,
        leftMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=20,
        textColor=colors.darkblue,
        spaceAfter=20,
    )

    body_style = ParagraphStyle(
        "CustomBody", parent=styles["BodyText"], fontSize=11, leading=17, spaceAfter=10
    )

    story = []

    story.append(Paragraph(escape(title), title_style))
    story.append(Spacer(1, 15))

    paragraphs = content.split("\n\n")

    for paragraph in paragraphs:
        if paragraph.strip():
            safe_text = escape(paragraph).replace("\n", "<br/>")
            story.append(Paragraph(safe_text, body_style))

    def add_page_number(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 9)
        canvas.drawCentredString(A4[0] / 2, 0.4 * inch, f"Page {doc.page}")
        canvas.restoreState()

    document.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)

    print("PDF created successfully!")


if __name__ == "__main__":
    title = "Artificial Intelligence"

    content = """
1. Introduction

Artificial Intelligence allows machines to perform tasks
that normally require human intelligence.

2. Applications

AI is used in healthcare, education and transportation.

3. Machine Learning

Machine learning allows computers to learn from data.
"""

    create_pdf(title, content, "my_first_report.pdf")
