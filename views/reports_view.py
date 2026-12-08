import customtkinter as ctk
from datetime import date, datetime
from controllers.report_controller import ReportController
from tkinter import messagebox

class ReportsView:

    def __init__(self,parent,user):

        self.parent=parent
        self.user=user
        self.report_controller=ReportController()

        # Reports Window
        self.window=ctk.CTkToplevel(self.parent)

        self.window.title("FinTrack - Reports")

        self.window.geometry("650x500")

        self.window.resizable(False,False)

        # Main Frame
        self.main_frame=ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=25
        )

        # Page Heading
        self.heading=ctk.CTkLabel(
            self.main_frame,
            text="Financial Reports",
            font=("Arial",28,"bold")
        )

        self.heading.pack(pady=(10,5))

        # Description
        self.description=ctk.CTkLabel(
            self.main_frame,
            text="Generate and receive your financial report through email.",
            font=("Arial",13),
            text_color="#94A3B8"
        )

        self.description.pack(pady=5)

        # Date Frame
        self.date_frame=ctk.CTkFrame(
            self.main_frame,
            fg_color="#1E293B",
            corner_radius=12
        )

        self.date_frame.pack(
            fill="x",
            padx=20,
            pady=30
        )

        # Start Date Label
        self.start_label=ctk.CTkLabel(
            self.date_frame,
            text="Start Date (YYYY-MM-DD)",
            font=("Arial",14)
        )

        self.start_label.pack(
            anchor="w",
            padx=25,
            pady=(20,5)
        )

        # Current Month Starting Date
        today=date.today()

        start_date=today.replace(day=1)

        self.start_entry=ctk.CTkEntry(
            self.date_frame,
            width=300,
            height=40,
            font=("Arial",14)
        )

        self.start_entry.pack(
            padx=25,
            pady=5
        )

        self.start_entry.insert(
            0,
            start_date.strftime("%Y-%m-%d")
        )

        # End Date Label
        self.end_label=ctk.CTkLabel(
            self.date_frame,
            text="End Date (YYYY-MM-DD)",
            font=("Arial",14)
        )

        self.end_label.pack(
            anchor="w",
            padx=25,
            pady=(15,5)
        )

        # Current Date
        self.end_entry=ctk.CTkEntry(
            self.date_frame,
            width=300,
            height=40,
            font=("Arial",14)
        )

        self.end_entry.pack(
            padx=25,
            pady=(5,20)
        )

        self.end_entry.insert(
            0,
            today.strftime("%Y-%m-%d")
        )

            # Send Report Button
        self.send_button=ctk.CTkButton(
            self.main_frame,
            text="Send PDF Report",
            width=220,
            height=45,
            font=("Arial",15,"bold"),
            command=self.send_report
        )

        self.send_button.pack(pady=15)

        # Status Message
        self.status_label=ctk.CTkLabel(
            self.main_frame,
            text="Report will be sent to your registered email.",
            font=("Arial",14,"bold"),
            text_color="#94A3B8",
            height=35,
            wraplength=500
        )

        self.status_label.pack(
            pady=15
        )

    def send_report(self):

        print("Send Report Button Clicked!")
        # Start aur End Date read karna
        start_date=self.start_entry.get()
        end_date=self.end_entry.get()
         
        # Date format validate karna
        try:

            start_date=datetime.strptime(
                start_date,
                "%Y-%m-%d"
            ).date()

            end_date=datetime.strptime(
                end_date,
                "%Y-%m-%d"
            ).date()

        except ValueError:

            self.status_label.configure(
                text="Please enter valid dates (YYYY-MM-DD).",
                text_color="#EF4444"
            )

            return

        # Date range validate karna
        if start_date>end_date:

            self.status_label.configure(
                text="Start date cannot be after end date.",
                text_color="#EF4444"
            )

            return

        # Button temporarily disable karna
        self.send_button.configure(
            state="disabled",
            text="Sending..."
        )

        self.status_label.configure(
            text="Generating and sending your report...",
            text_color="#FACC15"
        )
        self.window.update_idletasks()

        try:

            print("Calling Report Controller...")
            print("User ID:",self.user["user_id"])
            print("User Email Available:",bool(self.user.get("email")))
            # Controller ko dates string format mein dena
            result=self.report_controller.generate_and_send_report(
                self.user,
                start_date.strftime("%Y-%m-%d"),
                end_date.strftime("%Y-%m-%d")
            )

            print("Controller Result:",result)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Your PDF Report has been sent successfully!"
                )

            else:

                messagebox.showwarning(
                    "No Transactions",
                    "No transactions found for selected dates."
                )

        except Exception as e:

            print("Report Error:",e)

            messagebox.showerror(
                "Error",
                "Failed to send report. Please try again."
            )

        finally:

            self.send_button.configure(
                state="normal",
                text="Send PDF Report"
            )