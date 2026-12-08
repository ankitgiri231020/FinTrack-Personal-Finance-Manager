import customtkinter as ctk
from tkinter import messagebox
from controllers.auth_controller import AuthController

class RegisterView:

    def __init__(self,parent):

        self.parent=parent
        self.auth=AuthController()

        self.window=ctk.CTkToplevel(parent)

        self.window.title("FinTrack - Register")
        self.window.geometry("500x600")
        self.window.resizable(False,False)

        self.window.transient(parent)

        self.heading=ctk.CTkLabel(
            self.window,
            text="Create Account",
            font=("Arial",30,"bold")
        )
        self.heading.pack(pady=30)

        self.name_entry=ctk.CTkEntry(
            self.window,
            placeholder_text="Full Name",
            width=300,
            height=40
        )
        self.name_entry.pack(pady=12)

        self.email_entry=ctk.CTkEntry(
            self.window,
            placeholder_text="Email Address",
            width=300,
            height=40
        )
        self.email_entry.pack(pady=12)

        self.password_entry=ctk.CTkEntry(
            self.window,
            placeholder_text="Password",
            show="*",
            width=300,
            height=40
        )
        self.password_entry.pack(pady=12)

        self.confirm_entry=ctk.CTkEntry(
            self.window,
            placeholder_text="Confirm Password",
            show="*",
            width=300,
            height=40
        )
        self.confirm_entry.pack(pady=12)

        self.register_button=ctk.CTkButton(
            self.window,
            text="Create Account",
            width=300,
            height=40,
            command=self.register
        )
        self.register_button.pack(pady=25)

    def register(self):

        full_name=self.name_entry.get()
        email=self.email_entry.get()
        password=self.password_entry.get()
        confirm_password=self.confirm_entry.get()

        if password!=confirm_password:
            messagebox.showerror(
                "Error",
                "Passwords do not match!"
            )
            return

        success,message=self.auth.register(
            full_name,
            email,
            password
        )

        if success:
            messagebox.showinfo("Success",message)
            self.window.destroy()

        else:
            messagebox.showerror("Registration Failed",message)