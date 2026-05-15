"""
Script to convert sample resume text files to PDF format.
This makes the sample data realistic for testing the Resume Ranker.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import os

def create_pdf_from_text(text_file_path, pdf_file_path):
    """Convert a text file to a PDF with basic formatting."""
    
    # Read the text content
    with open(text_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create PDF document
    doc = SimpleDocTemplate(
        pdf_file_path,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor='#1a1a1a',
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=10,
        textColor='#4a4a4a',
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=12,
        textColor='#2c3e50',
        spaceAfter=6,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=9,
        textColor='#333333',
        spaceAfter=6,
        alignment=TA_LEFT,
        fontName='Helvetica'
    )
    
    # Parse the content
    lines = content.split('\n')
    
    for i, line in enumerate(lines):
        line = line.strip()
        
        if not line:
            elements.append(Spacer(1, 0.1*inch))
            continue
        
        # First line is typically the name (title)
        if i == 0:
            elements.append(Paragraph(line, title_style))
        # Second line is typically the role (subtitle)
        elif i == 1:
            elements.append(Paragraph(line, subtitle_style))
        # Section headings (all caps or specific keywords)
        elif line.isupper() or line in ['PROFESSIONAL SUMMARY', 'SUMMARY', 'PROFILE', 'BIO',
                                         'TECHNICAL SKILLS', 'SKILLS', 'CORE SKILLS', 'TECHNICAL EXPERTISE',
                                         'PROFESSIONAL EXPERIENCE', 'WORK EXPERIENCE', 'EXPERIENCE', 
                                         'WORK HISTORY', 'PROFESSIONAL BACKGROUND',
                                         'EDUCATION', 'PROJECTS', 'PROJECTS & ACHIEVEMENTS', 
                                         'NOTABLE PROJECTS', 'SELECTED PROJECTS',
                                         'CERTIFICATIONS', 'PUBLICATIONS & CERTIFICATIONS',
                                         'ADDITIONAL INFORMATION', 'STRENGTHS', 'AREAS FOR GROWTH',
                                         'LIMITATIONS', 'INTERESTS', 'NOTES']:
            elements.append(Paragraph(line, heading_style))
        else:
            # Escape special characters for reportlab
            line = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            elements.append(Paragraph(line, body_style))
    
    # Build PDF
    doc.build(elements)
    print(f"Created: {pdf_file_path}")

def main():
    """Convert all resume text files to PDFs."""
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Define the text files to convert
    text_files = [
        'resume_sarah_chen.txt',
        'resume_michael_rodriguez.txt',
        'resume_jennifer_wong.txt',
        'resume_alex_thompson.txt',
        'resume_david_kim.txt'
    ]
    
    print("Converting resume text files to PDFs...\n")
    
    for text_file in text_files:
        text_path = os.path.join(script_dir, text_file)
        pdf_path = os.path.join(script_dir, text_file.replace('.txt', '.pdf'))
        
        if os.path.exists(text_path):
            try:
                create_pdf_from_text(text_path, pdf_path)
            except Exception as e:
                print(f"Error converting {text_file}: {e}")
        else:
            print(f"File not found: {text_path}")
    
    print("\n✓ PDF conversion complete!")
    print(f"\nPDF files are ready in: {script_dir}")
    print("\nYou can now upload these PDFs to test the Resume Ranker application.")

if __name__ == "__main__":
    main()
