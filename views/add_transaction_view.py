import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

class AddTransactionView:

    def __init__(self,parent,user,transaction_controller,dashboard,transaction_type="income",transaction=None,all_transactions_view=None):

        self.parent=parent
        self.user=user
        self.transaction_controller=transaction_controller
        self.dashboard=dashboard
        if transaction is not None:
            self.initial_type=transaction["transaction_type"]
        else:
            self.initial_type=transaction_type 
        self.transaction=transaction
        self.all_transactions_view=all_transactions_view 

        self.window=ctk.CTkToplevel(self.parent)

        self.window.title("Add Transaction")
        self.window.geometry("500x700")

        self.window.grab_set()

        self.main_frame=ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        self.heading=ctk.CTkLabel(
            self.main_frame,
            text="Add New Transaction",
            font=("Arial",24,"bold")
        )

        self.heading.pack(
            pady=(10,20)
        )

        self.type_label=ctk.CTkLabel(
            self.main_frame,
            text="Transaction Type",
            font=("Arial",14,"bold")
        )

        self.type_label.pack(
            anchor="w",
            pady=(10,5)
        )

        self.transaction_type=ctk.CTkOptionMenu(
            self.main_frame,
            values=["income","expense"],
            width=400
        )
        self.transaction_type.set(self.initial_type)

        self.transaction_type.pack(
            pady=(0,10)
        )

        self.amount_label=ctk.CTkLabel(
            self.main_frame,
            text="Amount",
            font=("Arial",14,"bold")
        )

        self.amount_label.pack(
            anchor="w",
            pady=(10,5)
        )

        self.amount_entry=ctk.CTkEntry(
            self.main_frame,
            placeholder_text="Enter amount",
            width=400
        )

        self.amount_entry.pack(
            pady=(0,10)
        )

        self.category_label=ctk.CTkLabel(
            self.main_frame,
            text="Category",
            font=("Arial",14,"bold")
        )

        self.category_label.pack(
            anchor="w",
            pady=(10,5)
        )

        categories=self.transaction_controller.get_user_categories(
            self.user["user_id"],
    self.initial_type
        )

        self.category_options={}

        for category in categories:
            self.category_options[category["category_name"]]=category["category_id"]

        self.category_menu=ctk.CTkOptionMenu(
            self.main_frame,
            values=list(self.category_options.keys()),
            width=400
        )

        self.category_menu.pack(
            pady=(0,10)
        )

        self.payment_label=ctk.CTkLabel(
            self.main_frame,
            text="Payment Method",
            font=("Arial",14,"bold")
        )

        self.payment_label.pack(
            anchor="w",
            pady=(10,5)
        )

        payment_methods=self.transaction_controller.get_user_payment_methods(
            self.user["user_id"]
        )

        self.payment_options={}

        for payment in payment_methods:
            self.payment_options[payment["method_name"]]=payment["payment_id"]

        self.payment_menu=ctk.CTkOptionMenu(
            self.main_frame,
            values=list(self.payment_options.keys()),
            width=400
        )

        self.payment_menu.pack(
            pady=(0,10)
        )

        self.description_label=ctk.CTkLabel(
            self.main_frame,
            text="Description",
            font=("Arial",14,"bold")
        )

        self.description_label.pack(
            anchor="w",
            pady=(10,5)
        )

        self.description_entry=ctk.CTkEntry(
            self.main_frame,
            placeholder_text="Enter transaction description",
            width=400
        )

        self.description_entry.pack(
            pady=(0,10)
        )

        self.date_label=ctk.CTkLabel(
            self.main_frame,
            text="Transaction Date",
            font=("Arial",14,"bold")
        )

        self.date_label.pack(
            anchor="w",
            pady=(10,5)
        )

        self.date_entry=ctk.CTkEntry(
            self.main_frame,
            placeholder_text="YYYY-MM-DD",
            width=400
        )

        self.date_entry.pack(
            pady=(0,15)
        )

        self.save_button=ctk.CTkButton(
        self.main_frame,
        text="Save Transaction",
        width=400,
        height=40,
        command=self.save_transaction
        )

        self.save_button.pack(
            pady=20
        )


                # Check whether form is opened in edit mode
        if self.transaction is not None:

            self.heading.configure(text="Edit Transaction")

            self.transaction_type.set(
                self.transaction["transaction_type"]
            )

            self.amount_entry.insert(
                0,
                str(self.transaction["amount"])
            )

            self.category_menu.set(
                self.transaction["category_name"]
            )

            self.payment_menu.set(
                self.transaction["method_name"]
            )

            self.description_entry.insert(
                0,
                self.transaction["description"] or ""
            )

            self.date_entry.insert(
                0,
                str(self.transaction["transaction_date"])
            )

            self.save_button.configure(text="Update Transaction")

    def save_transaction(self):

        user_id=self.user["user_id"]

        # Amount validation
        amount_text=self.amount_entry.get()

        if amount_text=="":
            messagebox.showwarning("Warning","Please enter amount")
            return

        try:
            amount=float(amount_text)
        except ValueError:
            messagebox.showerror("Invalid Amount","Please enter a valid number")
            return

        if amount<=0:
            messagebox.showwarning("Invalid Amount","Amount must be greater than zero")
            return

        transaction_type=self.transaction_type.get()

        selected_category=self.category_menu.get()

        if selected_category not in self.category_options:
            messagebox.showwarning("Warning","Please select a valid category")
            return

        selected_payment=self.payment_menu.get()

        if selected_payment not in self.payment_options:
            messagebox.showwarning("Warning","Please select a valid payment method")
            return

        category_id=self.category_options[selected_category]
        payment_id=self.payment_options[selected_payment]



        description=self.description_entry.get()
        transaction_date=self.date_entry.get()

        if transaction_date=="":
            messagebox.showwarning("Warning","Please enter transaction date")
            return

        try:
            datetime.strptime(transaction_date,"%Y-%m-%d")

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please enter date in YYYY-MM-DD format"
            )
            return

        if self.transaction is None:

            # Add mode: new transaction insert hogi
            self.transaction_controller.add_transaction(
                user_id,
                category_id,
                payment_id,
                amount,
                transaction_type,
                description,
                transaction_date
            )

            messagebox.showinfo(
                "Success",
                "Transaction added successfully!"
            )

        else:

            # Edit mode: existing transaction update hogi
            self.transaction_controller.update_transaction(
                self.transaction["transaction_id"],
                user_id,
                category_id,
                payment_id,
                amount,
                transaction_type,
                description,
                transaction_date
            )

            messagebox.showinfo(
                "Success",
                "Transaction updated successfully!"
            )

        self.window.destroy()

        if self.all_transactions_view is not None:
            self.all_transactions_view.refresh_transactions()

        if self.dashboard is not None:
            self.dashboard.refresh_dashboard()