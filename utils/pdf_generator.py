from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def create_pdf(text: str, path: str, title: str = "Resume"):
    doc = SimpleDocTemplate(path, pagesize=letter)
    styles = getSampleStyleSheet()
    flow = []

    flow.append(Paragraph(f"<b>{title}</b>", styles["Title"]))
    flow.append(Spacer(1, 12))

    for block in text.split("\n\n"):
        # replace single newlines inside block with <br/> for paragraphs
        html = block.replace("\n", "<br/>")
        flow.append(Paragraph(html, styles["Normal"]))
        flow.append(Spacer(1, 8))

    doc.build(flow)
