import customtkinter as ctk
from controllers.transaction_controller import TransactionController
from views.add_transaction_view import AddTransactionView
from views.all_transactions_view import AllTransactionsView
from views.reports_view import ReportsView
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class DashboardView:

    def __init__(self,parent,user):

        self.parent=parent
        self.user=user
        self.transaction_controller=TransactionController()

        self.dashboard_frame=ctk.CTkFrame(
            self.parent
        )

        self.dashboard_frame.pack(
            fill="both",
            expand=True
        )

        self.sidebar=ctk.CTkFrame(
            self.dashboard_frame,
            fg_color="#1E293B",
            width=200
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )
        self.sidebar.pack_propagate(False)

        self.logo=ctk.CTkLabel(
            self.sidebar,
            text="FinTrack",
            font=("Arial",26,"bold"),
            text_color="#FFFFFF"
        )

        self.logo.pack(pady=(30,5))


        self.tagline=ctk.CTkLabel(
            self.sidebar,
            text="Manage Your Money",
            font=("Arial",11),
            text_color="#94A3B8"
        )

        self.tagline.pack(pady=5)


        self.dashboard_button=ctk.CTkButton(
            self.sidebar,
            text="Dashboard",
            width=170,
            height=40,
            font=("Arial",14),
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            text_color="white",
            anchor="w",
        )

        self.dashboard_button.pack(pady=20,padx=15)

                # Income Button
        self.income_button=ctk.CTkButton(
            self.sidebar,
            text="Income",
            width=170,
            height=40,
            fg_color="transparent",
            hover_color="#334155",
            text_color="white",
            anchor="w",
            command=lambda: self.open_add_transaction("income")
        )

        self.income_button.pack(pady=8,padx=15)


        # Expenses Button
        self.expense_button=ctk.CTkButton(
            self.sidebar,
            text="Expenses",
            width=170,
            height=40,
            fg_color="transparent",
            hover_color="#334155",
            text_color="white",
            anchor="w",
            command=lambda: self.open_add_transaction("expense")
        )

        self.expense_button.pack(pady=8,padx=15)


        # Transactions Button
        self.transaction_button=ctk.CTkButton(
            self.sidebar,
            text="Transactions",
            width=170,
            height=40,
            fg_color="transparent",
            hover_color="#334155",
            text_color="white",
            anchor="w",
            command=self.open_all_transactions
        )

        self.transaction_button.pack(pady=8,padx=15)


        # Reports Button
        self.report_button=ctk.CTkButton(
            self.sidebar,
            text="Reports",
            width=170,
            height=40,
            fg_color="transparent",
            hover_color="#334155",
            text_color="white",
            anchor="w",
            command=self.open_reports
        )

        self.report_button.pack(pady=8,padx=15)

        self.logout_button=ctk.CTkButton(
            self.sidebar,
            text="Logout",
            width=170,
            height=40,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            text_color="white",
            anchor="w",
            command=self.logout
        )

        self.logout_button.pack(
            side="bottom",
            pady=20,
            padx=15
        )

        self.main_content=ctk.CTkFrame(
            self.dashboard_frame,
            fg_color="#242424"
        )

        self.main_content.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.heading=ctk.CTkLabel(
            self.main_content,
            text="FinTrack Dashboard",
            font=("Arial",30,"bold")
        )

        self.heading.pack(pady=30)

        self.welcome_label=ctk.CTkLabel(
            self.main_content,
            text="Welcome, "+self.user["full_name"]+"!",
            font=("Arial",20))

        self.welcome_label.pack(pady=10)

                # Cards aur chart ke liye top section
        self.top_section=ctk.CTkFrame(
            self.main_content,
            fg_color="transparent"
        )

        self.top_section.pack(
            fill="x",
            padx=20,
            pady=(10,5)
        )

        # Left side: Summary cards
        self.cards_frame=ctk.CTkFrame(
            self.top_section,
            fg_color="transparent"
        )

        self.cards_frame.grid(
            row=0,
            column=0,
            sticky="nw",
            padx=(0,10)
        )

        # Right side: Chart ke liye jagah
        self.chart_frame=ctk.CTkFrame(
            self.top_section,
            width=330,
            height=160,
            fg_color="#1E1E1E",
            corner_radius=10
        )

        self.chart_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(10,0)
        )

        self.top_section.grid_columnconfigure(0, weight=0)
        self.top_section.grid_columnconfigure(1, weight=1)


        self.chart_figure = Figure(figsize=(4, 2.5), dpi=100)

        self.chart_axes = self.chart_figure.add_subplot(111)

        self.chart_axes.set_title("Income vs Expenses")
        self.chart_axes.set_ylabel("Amount")

        self.chart_canvas = FigureCanvasTkAgg(
            self.chart_figure,
            master=self.chart_frame
        )

        self.chart_canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.balance_card=ctk.CTkFrame(
            self.cards_frame,
            width=170,
            height=120,
            fg_color="#1E3A5F",
            corner_radius=15
        )

        self.balance_card.grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

                # Balance Card Heading
        self.balance_title=ctk.CTkLabel(
            self.balance_card,
            text="Total Balance",
            font=("Arial",16),
            text_color="#BFDBFE"
        )

        self.balance_title.pack(
            anchor="w",
            padx=15,
            pady=(15,5)
        )


        # Balance Amount
        self.balance_amount=ctk.CTkLabel(
            self.balance_card,
            text="₹0.00",
            font=("Arial",26,"bold"),
            text_color="white"
        )

        self.balance_amount.pack(
            anchor="w",
            padx=15,
            pady=5
        )

                # Total Income Card
        self.income_card=ctk.CTkFrame(
            self.cards_frame,
            width=170,
            height=120,
            fg_color="#14532D",
            corner_radius=15
        )

        self.income_card.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        # Income Card Heading
        self.income_title=ctk.CTkLabel(
            self.income_card,
            text="Total Income",
            font=("Arial",16),
            text_color="#BBF7D0"
        )

        self.income_title.pack(
            anchor="w",
            padx=15,
            pady=(15,5)
        )

        # Income Amount
        self.income_amount=ctk.CTkLabel(
            self.income_card,
            text="₹0.00",
            font=("Arial",26,"bold"),
            text_color="white"
        )

        self.income_amount.pack(
            anchor="w",
            padx=15,
            pady=5
        )

        # Total Expenses Card
        self.expense_card=ctk.CTkFrame(
            self.cards_frame,
            width=170,
            height=120,
            fg_color="#7F1D1D",
            corner_radius=15
        )

        self.expense_card.grid(
            row=0,
            column=2,
            padx=10,
            pady=10
        )

        # Expenses Card Heading
        self.expense_title=ctk.CTkLabel(
            self.expense_card,
            text="Total Expenses",
            font=("Arial",16),
            text_color="#FECACA"
        )

        self.expense_title.pack(
            anchor="w",
            padx=15,
            pady=(15,5)
        )

        # Expenses Amount
        self.expense_amount=ctk.CTkLabel(
            self.expense_card,
            text="₹0.00",
            font=("Arial",26,"bold"),
            text_color="white"
        )

        self.expense_amount.pack(
            anchor="w",
            padx=15,
            pady=5
        )
                # Monthly Savings Card
        self.savings_card=ctk.CTkFrame(
            self.cards_frame,
            width=170,
            height=120,
            fg_color="#713F12",
            corner_radius=15
        )

        self.savings_card.grid(
            row=0,
            column=3,
            padx=10,
            pady=10
        )

        # Savings Card Heading
        self.savings_title=ctk.CTkLabel(
            self.savings_card,
            text="Monthly Savings",
            font=("Arial",16),
            text_color="#FDE68A"
        )

        self.savings_title.pack(
            anchor="w",
            padx=15,
            pady=(15,5)
        )

        # Savings Amount
        self.savings_amount=ctk.CTkLabel(
            self.savings_card,
            text="₹0.00",
            font=("Arial",26,"bold"),
            text_color="white"
        )

        self.savings_amount.pack(
            anchor="w",
            padx=15,
            pady=5
        )

                # Recent Transactions Section
        self.recent_frame=ctk.CTkFrame(
            self.main_content,
            fg_color="#1E1E1E",
            corner_radius=10
        )

        self.recent_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        # Recent Transactions Heading
        self.recent_title=ctk.CTkLabel(
            self.recent_frame,
            text="Recent Transactions",
            font=("Arial",22,"bold"),
            text_color="white"
        )

        self.recent_title.pack(
            anchor="w",
            padx=20,
            pady=20
        )

                # Table Header Frame
        self.table_header=ctk.CTkFrame(
            self.recent_frame,
            fg_color="#334155",
            corner_radius=8
        )

        self.table_header.pack(
            fill="x",
            padx=20,
            pady=5
        )

        self.table_header.grid_columnconfigure(0,weight=1)
        self.table_header.grid_columnconfigure(1,weight=3)
        self.table_header.grid_columnconfigure(2,weight=1)
        self.table_header.grid_columnconfigure(3,weight=1)

        # Date Heading
        self.date_heading=ctk.CTkLabel(
            self.table_header,
            text="Date",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.date_heading.grid(row=0,column=0,sticky="w",padx=20,pady=12)

        # Description Heading
        self.description_heading=ctk.CTkLabel(
            self.table_header,
            text="Description",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.description_heading.grid(row=0,column=1,sticky="w",padx=20,pady=12)

        # Type Heading
        self.type_heading=ctk.CTkLabel(
            self.table_header,
            text="Type",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.type_heading.grid(row=0,column=2,sticky="w",padx=20,pady=12)

        # Amount Heading
        self.amount_heading=ctk.CTkLabel(
            self.table_header,
            text="Amount",
            font=("Arial",14,"bold"),
            text_color="white"
        )
        self.amount_heading.grid(row=0,column=3,sticky="w",padx=20,pady=12)


        # Scrollable Transactions Container
        self.transactions_list_frame=ctk.CTkScrollableFrame(
            self.recent_frame,
            fg_color="transparent"
        )

        self.transactions_list_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )
    
        self.load_transaction_summary()
        self.load_recent_transactions()


    
    def load_transaction_summary(self):

        user_id=self.user["user_id"]

        summary=self.transaction_controller.get_transaction_summary(user_id)

        total_income=float(summary["total_income"])
        total_expenses=float(summary["total_expenses"])

        monthly_income=float(summary["monthly_income"])
        monthly_expenses=float(summary["monthly_expenses"])

        total_balance=total_income-total_expenses
        monthly_savings=monthly_income-monthly_expenses

        self.balance_amount.configure(
            text=f"₹{total_balance:.2f}"
        )

        self.income_amount.configure(
            text=f"₹{total_income:.2f}"
        )

        self.expense_amount.configure(
            text=f"₹{total_expenses:.2f}"
        )

        self.savings_amount.configure(
            text=f"₹{monthly_savings:.2f}"
        )

        self.chart_axes.clear()

        categories = ["Income", "Expenses"]
        amounts = [total_income, total_expenses]

        self.chart_axes.bar(categories, amounts)

        self.chart_axes.set_title("Income vs Expenses")
        self.chart_axes.set_ylabel("Amount (₹)")

        self.chart_figure.tight_layout()
        self.chart_canvas.draw()


    def load_recent_transactions(self):

        user_id=self.user["user_id"]

        transactions=self.transaction_controller.get_recent_transactions(user_id)

        if not transactions:

            self.no_transaction_label=ctk.CTkLabel(
                self.transactions_list_frame,
                text="No transactions found.",
                font=("Arial",14),
                text_color="#94A3B8"
            )

            self.no_transaction_label.pack(pady=30)

            return

        for transaction in transactions:

            self.create_transaction_row(transaction)

    def open_add_transaction(self, transaction_type="income"):
        AddTransactionView(
            self.parent,
            self.user,
            self.transaction_controller,
            self,
            transaction_type
        )

    def open_all_transactions(self):

        AllTransactionsView(
            self.parent,
            self.user,
            self.transaction_controller,
            self
        )

    def open_reports(self):

        ReportsView(
            self.parent,
            self.user
        )

    def create_transaction_row(self,transaction):

            # Create Row Frame
            row=ctk.CTkFrame(
                self.transactions_list_frame,
                fg_color="transparent"
            )

            row.pack(
                fill="x",
                padx=20,
                pady=5
            )

            # Configure Columns
            row.grid_columnconfigure(0,weight=1)
            row.grid_columnconfigure(1,weight=3)
            row.grid_columnconfigure(2,weight=1)
            row.grid_columnconfigure(3,weight=1)

            # Get Transaction Details
            date=transaction["transaction_date"].strftime("%d %b %Y")
            description=transaction["description"] or transaction["category_name"]
            transaction_type=transaction["transaction_type"]
            amount=float(transaction["amount"])

            # Set Colors
            if transaction_type=="income":
                color="#22C55E"
                amount_text=f"+₹{amount:.2f}"
            else:
                color="#EF4444"
                amount_text=f"-₹{amount:.2f}"

            # Date Label
            date_label=ctk.CTkLabel(
                row,
                text=date,
                font=("Arial",13),
                text_color="white"
            )
            date_label.grid(row=0,column=0,sticky="w",padx=15,pady=12)

            # Description Label
            description_label=ctk.CTkLabel(
                row,
                text=description,
                font=("Arial",13),
                text_color="white"
            )
            description_label.grid(row=0,column=1,sticky="w",padx=15,pady=12)

            # Transaction Type Label
            type_label=ctk.CTkLabel(
                row,
                text=transaction_type.capitalize(),
                font=("Arial",13),
                text_color=color
            )
            type_label.grid(row=0,column=2,sticky="w",padx=15,pady=12)

            # Amount Label
            amount_label=ctk.CTkLabel(
                row,
                text=amount_text,
                font=("Arial",13,"bold"),
                text_color=color
            )
            amount_label.grid(row=0,column=3,sticky="w",padx=15,pady=12)

    def refresh_dashboard(self):

        self.load_transaction_summary()

        for widget in self.transactions_list_frame.winfo_children():
            widget.destroy()

        self.load_recent_transactions()

    def logout(self):

        for widget in self.parent.winfo_children():
            widget.destroy()

        from views.login_view import LoginView
        LoginView(self.parent)