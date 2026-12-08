from services.transaction_service import TransactionService

from reports.pdf_report import generate_pdf_report

from services.gmail_service import send_pdf_report


class ReportController:

    def __init__(self):

        self.transaction_service=TransactionService()

    def generate_and_send_report(self,user,start_date,end_date):

            # User ID se transactions fetch karna
            transactions=self.transaction_service.get_transactions_by_date(
                user["user_id"],
                start_date,
                end_date
            )

            # Check karna ki transactions available hain ya nahi
            if not transactions:
                return False

            # PDF report generate karna
            pdf_file=generate_pdf_report(
                user["full_name"],
                transactions,
                start_date,
                end_date
            )

            # Registered email par PDF send karna
            send_pdf_report(
                user["email"],
                user["full_name"],
                pdf_file,
                start_date,
                end_date
            )

            return True