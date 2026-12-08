import customtkinter as ctk
from tkinter import messagebox

class AllTransactionsView:

    def __init__(self,parent,user,transaction_controller,dashboard):

        self.parent=parent
        self.user=user
        self.transaction_controller=transaction_controller
        self.dashboard=dashboard

        self.window=ctk.CTkToplevel(self.parent)

        self.window.title("All Transactions")
        self.window.geometry("1100x650")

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
            text="All Transactions",
            font=("Arial",26,"bold")
        )

        self.heading.pack(
            anchor="w",
            pady=(5,20)
        )

        self.table_frame=ctk.CTkFrame(
            self.main_frame,
            fg_color="#1E293B",
            corner_radius=10
        )

        self.table_frame.pack(
            fill="both",
            expand=True,
            pady=10
        )

        self.table_header=ctk.CTkFrame(
            self.table_frame,
            fg_color="#334155",
            height=45
        )

        self.table_header.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.table_header.pack_propagate(False)

                # Table Column Headings

        self.date_heading=ctk.CTkLabel(
            self.table_header,
            text="Date",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.date_heading.place(relx=0.02,rely=0.5,anchor="w")


        self.description_heading=ctk.CTkLabel(
            self.table_header,
            text="Description",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.description_heading.place(relx=0.15,rely=0.5,anchor="w")


        self.category_heading=ctk.CTkLabel(
            self.table_header,
            text="Category",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.category_heading.place(relx=0.36,rely=0.5,anchor="w")


        self.payment_heading=ctk.CTkLabel(
            self.table_header,
            text="Payment",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.payment_heading.place(relx=0.54,rely=0.5,anchor="w")


        self.type_heading=ctk.CTkLabel(
            self.table_header,
            text="Type",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.type_heading.place(relx=0.72,rely=0.5,anchor="w")


        self.amount_heading=ctk.CTkLabel(
            self.table_header,
            text="Amount",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.amount_heading.place(relx=0.78,rely=0.5,anchor="w")



        self.action_heading=ctk.CTkLabel(
            self.table_header,
            text="Action",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.action_heading.place(relx=0.94,rely=0.5,anchor="e")

        self.transactions_list_frame=ctk.CTkScrollableFrame(
            self.table_frame,
            fg_color="transparent"
        )

        self.transactions_list_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0,10)
        )

        self.load_all_transactions()

    def load_all_transactions(self):

            user_id=self.user["user_id"]

            transactions=self.transaction_controller.get_all_transactions(user_id)

            if not transactions:

                self.no_data_label=ctk.CTkLabel(
                    self.transactions_list_frame,
                    text="No transactions found.",
                    font=("Arial",15)
                )

                self.no_data_label.pack(pady=30)

                return

            for transaction in transactions:
                self.create_transaction_row(transaction)

    def create_transaction_row(self,transaction):

        self.row_frame=ctk.CTkFrame(
            self.transactions_list_frame,
            fg_color="#1E293B",
            height=50
        )

        self.row_frame.pack(
            fill="x",
            padx=5,
            pady=3
        )

        self.row_frame.pack_propagate(False)

        # Date
        self.date_label=ctk.CTkLabel(
            self.row_frame,
            text=str(transaction["transaction_date"]),
            font=("Arial",12)
        )
        self.date_label.place(relx=0.02,rely=0.5,anchor="w")

        # Description
        self.description_label=ctk.CTkLabel(
            self.row_frame,
            text=transaction["description"] or "-",
            font=("Arial",12)
        )
        self.description_label.place(relx=0.15,rely=0.5,anchor="w")

        # Category
        self.category_label=ctk.CTkLabel(
            self.row_frame,
            text=transaction["category_name"],
            font=("Arial",12)
        )
        self.category_label.place(relx=0.36,rely=0.5,anchor="w")

        # Payment Method
        self.payment_label=ctk.CTkLabel(
            self.row_frame,
            text=transaction["method_name"],
            font=("Arial",12)
        )
        self.payment_label.place(relx=0.54,rely=0.5,anchor="w")

        # Transaction Type
        transaction_type=transaction["transaction_type"]

        if transaction_type=="income":
            color="#22C55E"
            amount_text="Income"
            amount_sign="+"
        else:
            color="#EF4444"
            amount_text="Expense"
            amount_sign="-"

        self.type_label=ctk.CTkLabel(
            self.row_frame,
            text=amount_text,
            text_color=color,
            font=("Arial",12,"bold")
        )
        self.type_label.place(relx=0.72,rely=0.5,anchor="w")

        # Amount
        amount=float(transaction["amount"])

        self.amount_label=ctk.CTkLabel(
            self.row_frame,
            text=f"{amount_sign}₹{amount:.2f}",
            text_color=color,
            font=("Arial",12,"bold")
        )
        self.amount_label.place(relx=0.78,rely=0.5,anchor="w")

                # Edit Button
        self.edit_button=ctk.CTkButton(
            self.row_frame,
            text="Edit",
            width=55,
            height=28,
            command=lambda transaction=transaction: self.open_edit_transaction(transaction)
        )

        self.edit_button.place(relx=0.94,rely=0.5,anchor="e")

        self.delete_button=ctk.CTkButton(
            self.row_frame,
            text="Delete",
            width=55,
            height=28,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=lambda transaction=transaction: self.delete_transaction(transaction)
        )

        self.delete_button.place(relx=0.99,rely=0.5,anchor="e")

    def refresh_transactions(self):
        # Purani transaction rows clear karo
        for widget in self.transactions_list_frame.winfo_children():
            widget.destroy()

        # Updated transactions dobara load karo
        self.load_all_transactions()

    def open_edit_transaction(self, transaction):
        from views.add_transaction_view import AddTransactionView

        AddTransactionView(
            self.parent,
            self.user,
            self.transaction_controller,
            self.dashboard,
            transaction_type=transaction["transaction_type"],
            transaction=transaction,
            all_transactions_view=self
        )

    def delete_transaction(self, transaction):

        confirm=messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this transaction?"
        )

        if confirm:

            transaction_id=transaction["transaction_id"]
            user_id=self.user["user_id"]

            result=self.transaction_controller.delete_transaction(
                transaction_id,
                user_id
            )

        if result:
                messagebox.showinfo(
                    "Success",
                    "Transaction deleted successfully!"
                )

                self.refresh_transactions()

                self.dashboard.refresh_dashboard()