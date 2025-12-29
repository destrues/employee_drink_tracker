"""
Generate a professional PDF user guide for the Employee Drink Tracker application.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, Image, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
import os

def create_header_footer(canvas, doc):
    """Add header and footer to each page."""
    canvas.saveState()
    
    # Footer
    canvas.setFont('Helvetica', 9)
    canvas.setFillColor(colors.grey)
    canvas.drawCentredString(
        letter[0] / 2,
        0.5 * inch,
        f"Employee Drink Tracker - User Guide | Page {doc.page}"
    )
    
    canvas.restoreState()

def create_user_guide():
    """Create the PDF user guide."""
    
    # Create PDF
    pdf_path = os.path.join(os.path.dirname(__file__), 'dist', 'Employee_Drink_Tracker_User_Guide.pdf')
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch,
        leftMargin=0.75*inch,
        rightMargin=0.75*inch
    )
    
    # Container for all content
    content = []
    
    # Custom styles
    styles = getSampleStyleSheet()
    
    # Title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1e3a8a'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Subtitle style
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#4b5563'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    # Section heading style
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1e3a8a'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    # Subheading style
    subheading_style = ParagraphStyle(
        'CustomSubheading',
        parent=styles['Heading3'],
        fontSize=13,
        textColor=colors.HexColor('#2563eb'),
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    # Body text style
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#1f2937'),
        spaceAfter=10,
        alignment=TA_JUSTIFY,
        leading=16
    )
    
    # Note style (for tips/warnings)
    note_style = ParagraphStyle(
        'CustomNote',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#374151'),
        leftIndent=20,
        rightIndent=20,
        spaceAfter=10,
        spaceBefore=5,
        leading=14
    )
    
    # ==================== TITLE PAGE ====================
    content.append(Spacer(1, 0.5*inch))
    content.append(Paragraph("Employee Drink Tracker", title_style))
    content.append(Paragraph("User Guide", subtitle_style))
    content.append(Spacer(1, 0.3*inch))
    
    # Welcome box
    welcome_data = [[Paragraph(
        "<b>Welcome!</b><br/><br/>"
        "This guide will help you use the Employee Drink Tracker application to "
        "analyze employee drink purchases from your Square POS export data. "
        "The application is simple to use and requires no technical knowledge.",
        body_style
    )]]
    
    welcome_table = Table(welcome_data, colWidths=[6.5*inch])
    welcome_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#eff6ff')),
        ('BORDER', (0, 0), (-1, -1), 2, colors.HexColor('#2563eb')),
        ('PADDING', (0, 0), (-1, -1), 15),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    content.append(welcome_table)
    content.append(Spacer(1, 0.3*inch))
    
    # Quick start box
    content.append(Paragraph("Quick Start", heading_style))
    
    quick_steps = [
        "Double-click <b>EmployeeDrinkTracker.exe</b> to launch the application",
        "Click <b>Import CSV</b> and select your Square export file",
        "Use the <b>View Modes</b> and <b>Date Filters</b> to analyze the data",
        "Click <b>Export to Excel</b> or <b>Export to PDF</b> to save your report"
    ]
    
    for i, step in enumerate(quick_steps, 1):
        content.append(Paragraph(f"{i}. {step}", body_style))
    
    content.append(PageBreak())
    
    # ==================== REQUIREMENTS ====================
    content.append(Paragraph("System Requirements", heading_style))
    
    req_data = [
        ['<b>Operating System</b>', 'Windows 10 or Windows 11'],
        ['<b>Installation</b>', 'None required - runs directly'],
        ['<b>Python</b>', 'Not required (built-in)'],
        ['<b>CSV File</b>', 'Square POS export with SEMP employee purchases'],
    ]
    
    req_table = Table(req_data, colWidths=[2*inch, 4.5*inch])
    req_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f3f4f6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d1d5db')),
        ('PADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
    ]))
    content.append(req_table)
    content.append(Spacer(1, 0.2*inch))
    
    # Important note box
    note_data = [[Paragraph(
        "<b>⚠️ Important:</b> Employee purchases must be tagged with the prefix "
        "<b>\"SEMP\"</b> in the Customer Name field of your Square POS system. "
        "For example: <i>SEMP John Doe</i>",
        note_style
    )]]
    
    note_table = Table(note_data, colWidths=[6.5*inch])
    note_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#fef3c7')),
        ('BORDER', (0, 0), (-1, -1), 1, colors.HexColor('#f59e0b')),
        ('PADDING', (0, 0), (-1, -1), 12),
    ]))
    content.append(note_table)
    
    content.append(PageBreak())
    
    # ==================== GETTING STARTED ====================
    content.append(Paragraph("Getting Started", heading_style))
    
    content.append(Paragraph("Launching the Application", subheading_style))
    content.append(Paragraph(
        "Locate the file <b>EmployeeDrinkTracker.exe</b> on your computer and double-click it to launch. "
        "The application window will open immediately.",
        body_style
    ))
    
    content.append(Paragraph("First-Time Security Warning", subheading_style))
    content.append(Paragraph(
        "When running the application for the first time, Windows may display a security warning "
        "that says <i>\"Windows protected your PC\"</i>. This is normal for unsigned applications.",
        body_style
    ))
    
    security_steps = [
        "Click <b>More info</b>",
        "Click <b>Run anyway</b>",
        "The application will launch"
    ]
    
    content.append(Paragraph("<b>To proceed:</b>", body_style))
    for step in security_steps:
        content.append(Paragraph(f"• {step}", body_style))
    
    content.append(Spacer(1, 0.1*inch))
    tip_data = [[Paragraph(
        "<b>💡 Tip:</b> This warning only appears the first time you run the application. "
        "After clicking \"Run anyway\" once, the application will open normally in the future.",
        note_style
    )]]
    
    tip_table = Table(tip_data, colWidths=[6.5*inch])
    tip_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#ecfdf5')),
        ('BORDER', (0, 0), (-1, -1), 1, colors.HexColor('#10b981')),
        ('PADDING', (0, 0), (-1, -1), 12),
    ]))
    content.append(tip_table)
    
    content.append(PageBreak())
    
    # ==================== USING THE APPLICATION ====================
    content.append(Paragraph("Using the Application", heading_style))
    
    # Step 1
    content.append(Paragraph("Step 1: Import Your CSV File", subheading_style))
    content.append(Paragraph(
        "Before you can view any data, you need to import a Square POS export CSV file.",
        body_style
    ))
    
    import_steps = [
        "Click the <b>Import CSV</b> button at the top of the window",
        "Browse to your Square export file and select it",
        "Click <b>Open</b>",
        "The application will load and filter the data automatically"
    ]
    
    for i, step in enumerate(import_steps, 1):
        content.append(Paragraph(f"{i}. {step}", body_style))
    
    content.append(Spacer(1, 0.1*inch))
    content.append(Paragraph(
        "After importing, you'll see a success message showing how many employee transactions were found. "
        "The date dropdowns will be populated with the available dates from your file.",
        body_style
    ))
    
    content.append(Spacer(1, 0.2*inch))
    
    # Step 2
    content.append(Paragraph("Step 2: Choose a View Mode", subheading_style))
    content.append(Paragraph(
        "The application offers two ways to view the data:",
        body_style
    ))
    
    view_data = [
        ['<b>Employee View</b>', 'Shows purchases for one employee at a time. Select the employee '
                                 'from the dropdown menu to see their individual drink purchases.'],
        ['<b>Consolidated View</b>', 'Shows all drinks purchased across all employees. Each drink '
                                      'displays the total quantity, cost, and which employees purchased it.'],
    ]
    
    view_table = Table(view_data, colWidths=[1.8*inch, 4.7*inch])
    view_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f3f4f6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d1d5db')),
        ('PADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
    ]))
    content.append(view_table)
    
    content.append(Spacer(1, 0.2*inch))
    
    # Step 3
    content.append(Paragraph("Step 3: Filter by Date (Optional)", subheading_style))
    content.append(Paragraph(
        "You can narrow down the data to a specific date range:",
        body_style
    ))
    
    filter_steps = [
        "Select a start date from the <b>From</b> dropdown",
        "Select an end date from the <b>To</b> dropdown",
        "Click <b>Apply Filter</b> to update the display",
        "Click <b>Clear</b> to reset and show all dates"
    ]
    
    for i, step in enumerate(filter_steps, 1):
        content.append(Paragraph(f"{i}. {step}", body_style))
    
    content.append(PageBreak())
    
    # Step 4
    content.append(Paragraph("Step 4: Review the Data", subheading_style))
    content.append(Paragraph(
        "The main display area shows a table with the filtered data. "
        "At the bottom of the display, you'll see:",
        body_style
    ))
    
    summary_items = [
        "<b>Total Items:</b> The total quantity of drinks purchased",
        "<b>Total Cost:</b> The total dollar amount spent"
    ]
    
    for item in summary_items:
        content.append(Paragraph(f"• {item}", body_style))
    
    content.append(Spacer(1, 0.2*inch))
    
    # Step 5
    content.append(Paragraph("Step 5: Export Your Report (Optional)", subheading_style))
    content.append(Paragraph(
        "Once you're satisfied with the filtered view, you can export the data:",
        body_style
    ))
    
    export_data = [
        ['<b>Export to Excel</b>', 'Creates a spreadsheet (.xlsx) file that you can open in Microsoft Excel '
                                   'or Google Sheets. Great for further analysis or sharing with others.'],
        ['<b>Export to PDF</b>', 'Creates a professional-looking report (.pdf) that\'s ready to print '
                                 'or email. Perfect for record-keeping or management reports.'],
    ]
    
    export_table = Table(export_data, colWidths=[1.8*inch, 4.7*inch])
    export_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f3f4f6')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d1d5db')),
        ('PADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
    ]))
    content.append(export_table)
    
    content.append(Spacer(1, 0.1*inch))
    content.append(Paragraph(
        "To export: Click the desired export button, choose where to save the file, and click Save.",
        body_style
    ))
    
    content.append(PageBreak())
    
    # ==================== DATA FORMAT ====================
    content.append(Paragraph("Understanding Your Data", heading_style))
    
    content.append(Paragraph("CSV File Format", subheading_style))
    content.append(Paragraph(
        "The application expects a Square POS export with these columns:",
        body_style
    ))
    
    csv_columns = [
        "<b>Date:</b> Transaction date (e.g., 2025-12-10)",
        "<b>Time:</b> Transaction time (e.g., 7:30 PM)",
        "<b>Category:</b> Product category (Beer, wine, Liqour, Bar Drinks, EMP Beer)",
        "<b>Item:</b> Name of the drink",
        "<b>Qty:</b> Quantity purchased",
        "<b>Net Sales:</b> Price (with $ sign)",
        "<b>Customer Name:</b> Must start with <b>SEMP</b> for employee purchases"
    ]
    
    for col in csv_columns:
        content.append(Paragraph(f"• {col}", body_style))
    
    content.append(Spacer(1, 0.2*inch))
    
    content.append(Paragraph("Employee Naming Convention", subheading_style))
    content.append(Paragraph(
        "For the application to identify employee purchases, the Customer Name in your Square POS "
        "must follow this format:",
        body_style
    ))
    
    naming_data = [
        ['✅ Correct', '❌ Incorrect'],
        ['SEMP John Doe', 'John Doe'],
        ['SEMP Jane Smith', 'semp Jane Smith (lowercase)'],
        ['SEMP Michael Brown', 'Emp Michael Brown (wrong prefix)'],
    ]
    
    naming_table = Table(naming_data, colWidths=[3.25*inch, 3.25*inch])
    naming_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a8a')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d1d5db')),
        ('PADDING', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ]))
    content.append(naming_table)
    
    content.append(PageBreak())
    
    # ==================== TROUBLESHOOTING ====================
    content.append(Paragraph("Troubleshooting", heading_style))
    
    # Issue 1
    content.append(Paragraph("\"No SEMP employee drink transactions found\"", subheading_style))
    content.append(Paragraph(
        "If you see this error message after importing a CSV file, check the following:",
        body_style
    ))
    
    troubleshoot_1 = [
        "Customer Name must start with <b>SEMP</b> (all uppercase, case-sensitive)",
        "Category must be one of: Beer, wine, Liqour, Bar Drinks, or EMP Beer",
        "CSV file format matches Square POS export structure",
        "File contains at least one transaction meeting these criteria"
    ]
    
    for item in troubleshoot_1:
        content.append(Paragraph(f"• {item}", body_style))
    
    content.append(Spacer(1, 0.15*inch))
    
    # Issue 2
    content.append(Paragraph("Windows security warning appears", subheading_style))
    content.append(Paragraph(
        "This is normal behavior for unsigned applications. See the \"First-Time Security Warning\" "
        "section on page 2 for instructions on how to proceed.",
        body_style
    ))
    
    content.append(Spacer(1, 0.15*inch))
    
    # Issue 3
    content.append(Paragraph("Can't export to Excel or PDF", subheading_style))
    content.append(Paragraph(
        "If exporting fails, verify that:",
        body_style
    ))
    
    troubleshoot_3 = [
        "You have write permissions in the folder where you're trying to save",
        "The file name doesn't contain special characters",
        "A file with the same name isn't already open in another program",
        "You have enough disk space available"
    ]
    
    for item in troubleshoot_3:
        content.append(Paragraph(f"• {item}", body_style))
    
    content.append(Spacer(1, 0.15*inch))
    
    # Issue 4
    content.append(Paragraph("Application won't open or crashes", subheading_style))
    content.append(Paragraph(
        "Try these solutions:",
        body_style
    ))
    
    troubleshoot_4 = [
        "Right-click the .exe file and select <b>Run as administrator</b>",
        "Check if your antivirus software has blocked or quarantined the file",
        "Re-download the .exe file (it may have been corrupted)",
        "Ensure you're running Windows 10 or Windows 11 (64-bit)"
    ]
    
    for item in troubleshoot_4:
        content.append(Paragraph(f"• {item}", body_style))
    
    content.append(PageBreak())
    
    # ==================== TIPS & BEST PRACTICES ====================
    content.append(Paragraph("Tips & Best Practices", heading_style))
    
    tips = [
        ("<b>Organize Your Files:</b>", 
         "Keep your Square CSV exports organized by date range or month. This makes it easier to find "
         "and import the correct file."),
        
        ("<b>Consistent Naming:</b>", 
         "Always use the format <i>SEMP FirstName LastName</i> in your Square POS system. Consistency "
         "ensures all employee purchases are tracked correctly."),
        
        ("<b>Regular Exports:</b>", 
         "Export reports regularly (weekly or monthly) for your records. PDF format works well for "
         "permanent record-keeping."),
        
        ("<b>Date Range Filtering:</b>", 
         "Use the date filters to create reports for specific periods like pay periods, weeks, or months."),
        
        ("<b>Both View Modes:</b>", 
         "Check both Employee View (for individual tracking) and Consolidated View (for overall trends) "
         "to get complete insights."),
        
        ("<b>Backup Your Data:</b>", 
         "Keep copies of your Square CSV exports in a safe location as backups."),
    ]
    
    for title, description in tips:
        content.append(Paragraph(title, body_style))
        content.append(Paragraph(description, body_style))
        content.append(Spacer(1, 0.1*inch))
    
    content.append(PageBreak())
    
    # ==================== SUPPORT ====================
    content.append(Paragraph("Support & Contact", heading_style))
    
    support_data = [[Paragraph(
        "If you need assistance with the Employee Drink Tracker application, please contact your "
        "system administrator or the person who provided you with the software.<br/><br/>"
        "For technical issues, provide the following information:<br/>"
        "• Description of the problem<br/>"
        "• Steps you took before the issue occurred<br/>"
        "• Any error messages displayed<br/>"
        "• Your Windows version<br/><br/>"
        "This will help resolve issues more quickly.",
        body_style
    )]]
    
    support_table = Table(support_data, colWidths=[6.5*inch])
    support_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f3f4f6')),
        ('BORDER', (0, 0), (-1, -1), 1, colors.HexColor('#9ca3af')),
        ('PADDING', (0, 0), (-1, -1), 15),
    ]))
    content.append(support_table)
    
    content.append(Spacer(1, 0.3*inch))
    
    # Version info
    content.append(Spacer(1, 0.5*inch))
    version_style = ParagraphStyle(
        'Version',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.grey,
        alignment=TA_CENTER
    )
    content.append(Paragraph("Employee Drink Tracker - Version 1.0", version_style))
    content.append(Paragraph("User Guide - December 2025", version_style))
    
    # Build PDF
    doc.build(content, onFirstPage=create_header_footer, onLaterPages=create_header_footer)
    
    print(f"✅ PDF User Guide created successfully!")
    print(f"📄 Location: {pdf_path}")
    print(f"📊 File size: {os.path.getsize(pdf_path) / 1024:.1f} KB")

if __name__ == "__main__":
    create_user_guide()
