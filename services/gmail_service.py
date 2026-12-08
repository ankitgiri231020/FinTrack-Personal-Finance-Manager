import os
import base64

from pathlib import Path
from email.message import EmailMessage

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Project folder ka path
BASE_DIR = Path(__file__).resolve().parent.parent

# Google OAuth files ke paths
CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

# Gmail send permission
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


# Gmail authentication function
def get_gmail_service():

    creds=None

    # Check karo token file already available hai ya nahi
    if TOKEN_FILE.exists():

        creds=Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES
        )

    # Agar credentials valid nahi hain
    if not creds or not creds.valid:

        # Agar token expire ho gaya hai
        if creds and creds.expired and creds.refresh_token:

            creds.refresh(Request())

        else:

            # Google OAuth authentication start karo
            flow=InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE),
                SCOPES
            )

            creds=flow.run_local_server(port=0)

        # Token ko save karo
        with open(TOKEN_FILE,"w") as token:

            token.write(creds.to_json())

    # Gmail API service create karo
    service=build(
        "gmail",
        "v1",
        credentials=creds
    )

    return service
def send_pdf_report(recipient_email,user_name,pdf_file,start_date,end_date):

    # Gmail service authenticate karna
    service=get_gmail_service()

    # Email message create karna
    message=EmailMessage()

    message["To"]=recipient_email
    message["Subject"]="Your FinTrack Financial Report"

    message.set_content(
        f"""
Hello {user_name},

Your FinTrack financial report is ready.

Report Period: {start_date} to {end_date}

Please find your PDF report attached.

Thank you for using FinTrack!
        """
    )

    # PDF file ko email attachment mein add karna
    pdf_data=pdf_file.getvalue()

    message.add_attachment(
        pdf_data,
        maintype="application",
        subtype="pdf",
        filename="FinTrack_Report.pdf"
    )

    # Email ko Base64 format mein convert karna
    raw_message=base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    # Gmail API se email send karna
    service.users().messages().send(
        userId="me",
        body={"raw":raw_message}
    ).execute()

    return True