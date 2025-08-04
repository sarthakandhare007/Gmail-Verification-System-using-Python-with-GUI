import smtplib
import random
from tkinter import *
from tkinter import messagebox

# Email credentials (use App Password from Gmail)
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "your_app_password"

otp = ''

def send_otp():
    global otp
    user_email = email_entry.get()
    if user_email == "":
        messagebox.showerror("Error", "Please enter your email")
        return

    # Generate 6-digit OTP
    otp = str(random.randint(100000, 999999))

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        message = f"Your OTP for verification is: {otp}"
        server.sendmail(SENDER_EMAIL, user_email, message)
        server.quit()
        messagebox.showinfo("Success", f"OTP sent to {user_email}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email.\n{str(e)}")

def verify_otp():
    user_otp = otp_entry.get()
    if user_otp == otp:
        messagebox.showinfo("Success", "Email Verified Successfully!")
    else:
        messagebox.showerror("Failed", "Invalid OTP")

# GUI Setup
root = Tk()
root.title("Gmail OTP Verification")
root.geometry("400x300")
root.resizable(False, False)

Label(root, text="Enter your email:", font=("Arial", 12)).pack(pady=10)
email_entry = Entry(root, width=30, font=("Arial", 12))
email_entry.pack()

Button(root, text="Send OTP", command=send_otp, bg="blue", fg="white", font=("Arial", 12)).pack(pady=10)

Label(root, text="Enter OTP:", font=("Arial", 12)).pack(pady=10)
otp_entry = Entry(root, width=10, font=("Arial", 12))
otp_entry.pack()

Button(root, text="Verify OTP", command=verify_otp, bg="green", fg="white", font=("Arial", 12)).pack(pady=20)

root.mainloop()
