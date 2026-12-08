import customtkinter as ctk

from tkinter import messagebox
from controllers.auth_controller import AuthController

class LoginView:
    def __init__(self, root=None):

        if root is None:
            self.root=ctk.CTk()
            self.is_main=True
        else:
            self.root=root
            self.is_main=False

        self.root.title("FinTrack - Login")
        self.root.geometry("900x600")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.auth=AuthController()

        self.heading=ctk.CTkLabel(
            self.root,
            text="Welcome to FinTrack",
            font=("Arial",30,"bold")
        )
        self.heading.pack(pady=40)


        self.email_entry=ctk.CTkEntry(
            self.root,
            placeholder_text="Enter your email",
            width=300,
            height=40
        )
        self.email_entry.pack(pady=15)

        self.password_entry=ctk.CTkEntry(
            self.root,
            placeholder_text="Enter your password",
            show="*",
            width=300,
            height=40
        )
        self.password_entry.pack(pady=15)

        self.login_button=ctk.CTkButton(
            self.root,
            text="Login",
            width=300,
            height=40,
            command=self.login
        )
        self.login_button.pack(pady=20)


        self.register_button=ctk.CTkButton(
            self.root,
            text="Create New Account",
            width=300,
            height=40,
            fg_color="transparent",
            border_width=1,
            command=self.open_register
        )

        self.register_button.pack(pady=10)

        if self.is_main:
           self.root.mainloop()

    def login(self):

        email=self.email_entry.get()
        password=self.password_entry.get()

        success,message,user=self.auth.login(email,password)

        if success:

           for widget in self.root.winfo_children():
               widget.destroy()

           from views.dashboard_view import DashboardView

           DashboardView(self.root,user)

        else:
            messagebox.showerror("Login Failed",message)

    def open_register(self):

         from views.register_view import RegisterView

         RegisterView(self.root)  