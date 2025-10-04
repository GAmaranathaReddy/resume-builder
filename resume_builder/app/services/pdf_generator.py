from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import navy, gray, black
from io import BytesIO

def create_pdf(content: str, template: str = "Default") -> bytes:
    """
    Generates a non-editable PDF from a string of content using a specified template.
    This version creates local, non-singleton styles to prevent state-related bugs.
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=30, bottomMargin=30, leftMargin=50, rightMargin=50)

    # --- Define Styles ---
    base_styles = getSampleStyleSheet()

    # Create local style instances based on the chosen template
    if template == "Classic":
        h1_style = ParagraphStyle(name='h1_classic', parent=base_styles['h1'], fontName='Times-Bold', fontSize=20, alignment=TA_CENTER)
        h2_style = ParagraphStyle(name='h2_classic', parent=base_styles['h2'], fontName='Times-Bold', fontSize=16)
        h3_style = ParagraphStyle(name='h3_classic', parent=base_styles['h3'], fontName='Times-Bold', fontSize=12)
        normal_style = ParagraphStyle(name='normal_classic', parent=base_styles['Normal'], fontName='Times-Roman', fontSize=10, leading=14)
    elif template == "Modern":
        h1_style = ParagraphStyle(name='h1_modern', parent=base_styles['h1'], fontName='Helvetica-Bold', fontSize=22, alignment=TA_CENTER, textColor=navy)
        h2_style = ParagraphStyle(name='h2_modern', parent=base_styles['h2'], fontName='Helvetica-Bold', fontSize=18, textColor=navy)
        h3_style = ParagraphStyle(name='h3_modern', parent=base_styles['h3'], fontName='Helvetica-Bold', fontSize=14, textColor=gray)
        normal_style = ParagraphStyle(name='normal_modern', parent=base_styles['Normal'], fontName='Helvetica', fontSize=11, leading=15)
    else: # Default
        h1_style = ParagraphStyle(name='h1_default', parent=base_styles['h1'], fontName='Helvetica-Bold', fontSize=18, spaceAfter=12)
        h2_style = ParagraphStyle(name='h2_default', parent=base_styles['h2'], fontName='Helvetica-Bold', fontSize=14, spaceAfter=10)
        h3_style = ParagraphStyle(name='h3_default', parent=base_styles['h3'], fontName='Helvetica-Bold', fontSize=12, spaceAfter=4)
        normal_style = ParagraphStyle(name='normal_default', parent=base_styles['Normal'], leading=14)

    # --- Parse Content and Build Story ---
    story = []
    lines = content.strip().split('\n')
    for line in lines:
        stripped_line = line.strip()
        if not stripped_line:
            continue

        if stripped_line.startswith('# '):
            story.append(Paragraph(stripped_line[2:], h1_style))
            if template == 'Classic':
                story.append(HRFlowable(width="80%", thickness=0.5, color=black, spaceBefore=1, spaceAfter=10))
        elif stripped_line.startswith('## '):
            story.append(Paragraph(stripped_line[3:], h2_style))
        elif stripped_line.startswith('### '):
            story.append(Paragraph(stripped_line[4:], h3_style))
        elif stripped_line.startswith('**') and stripped_line.endswith('**'):
            # This simplified approach for bolding is maintained.
            # For rich text, a more complex parser would be needed.
            story.append(Paragraph(stripped_line, normal_style))
        else:
            story.append(Paragraph(stripped_line, normal_style))

    doc.build(story)

    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes