from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.pagesizes import landscape

def generate_pdf_report(user_name,transactions,start_date,end_date):

    # PDF ko temporarily memory mein store karna
    pdf_file=BytesIO()

    # PDF document create karna
    document=SimpleDocTemplate(
        pdf_file,
        pagesize=landscape(A4),
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=30
    )

    # PDF ke elements store karne ke liye list
    elements=[]

    # Default styles load karna
    styles=getSampleStyleSheet()

    # Main heading
    title=Paragraph(
        "FinTrack - Financial Report",
        styles["Title"]
    )

    elements.append(title)

    # User name
    user_text=Paragraph(
        f"User: {user_name}",
        styles["Normal"]
    )

    elements.append(user_text)

    # Report date range
    date_text=Paragraph(
        f"Report Period: {start_date} to {end_date}",
        styles["Normal"]
    )

    elements.append(date_text)


        # Total Income aur Expenses calculate karna
    total_income=0
    total_expenses=0

    for transaction in transactions:

        amount=float(transaction["amount"])

        if transaction["transaction_type"]=="income":
            total_income=total_income+amount

        else:
            total_expenses=total_expenses+amount

    # Balance calculate karna
    total_balance=total_income-total_expenses

        # Financial Summary Heading
    summary_heading=Paragraph(
        "Financial Summary",
        styles["Heading2"]
    )

    elements.append(Spacer(1,20))
    elements.append(summary_heading)

    # Summary Data
    summary_data=[
        ["Total Income", "Total Expenses", "Total Balance"],
        [
            f"Rs. {total_income:.2f}",
            f"Rs. {total_expenses:.2f}",
            f"Rs. {total_balance:.2f}"
        ]
    ]

    summary_table=Table(
        summary_data,
        colWidths=[200,200,200]
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1E293B")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),
        ("BACKGROUND",(0,1),(-1,1),colors.HexColor("#E2E8F0")),
        ("TEXTCOLOR",(0,1),(-1,1),colors.black),
        ("ALIGN",(0,0),(-1,-1),"CENTER"),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("BOTTOMPADDING",(0,0),(-1,-1),12),
        ("TOPPADDING",(0,0),(-1,-1),12),
        ("GRID",(0,0),(-1,-1),1,colors.white)
    ]))

    elements.append(summary_table)

        # Transaction History Heading
    transaction_heading=Paragraph(
        "Transaction History",
        styles["Heading2"]
    )

    elements.append(Spacer(1,25))
    elements.append(transaction_heading)

    # Transaction Table Data
    transaction_data=[
        ["Date","Description","Category","Payment","Type","Amount"]
    ]

        # Add Transaction Records
    for transaction in transactions:

        transaction_date=str(transaction["transaction_date"])

        description=transaction["description"] or "-"

        category=transaction["category_name"]

        payment=transaction["method_name"]

        transaction_type=transaction["transaction_type"].capitalize()

        amount=float(transaction["amount"])

        transaction_data.append([
            transaction_date,
            description,
            category,
            payment,
            transaction_type,
            f"Rs. {amount:.2f}"
        ])


            # Create Transaction Table
    transaction_table=Table(
        transaction_data,
        colWidths=[85,180,120,120,90,110],
        repeatRows=1
    )

        # Design Transaction Table
    transaction_table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1E293B")),
        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

        ("ALIGN",(0,0),(-1,-1),"CENTER"),

        ("FONTSIZE",(0,0),(-1,-1),9),

        ("BOTTOMPADDING",(0,0),(-1,-1),10),
        ("TOPPADDING",(0,0),(-1,-1),10),

        ("GRID",(0,0),(-1,-1),0.5,colors.grey),

        ("ROWBACKGROUNDS",(0,1),(-1,-1),[
            colors.white,
            colors.HexColor("#F1F5F9")
        ])

    ]))

    elements.append(transaction_table)

    # PDF generate karna
    document.build(elements)

    # PDF ko starting position par lana
    pdf_file.seek(0)

    return pdf_file