import mysql.connector
from tkinter import *
from tkinter import messagebox
import smtplib
import random
import subprocess
import os
  
# Database Connection
def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password="", database="dkmart")

# SMTP Configuration
SENDER_EMAIL = "noreply.dkmart@gmail.com"
SENDER_PASSWORD = "aqba uzye lhtz xggs"

def validate_email(email):
    return "@" in email and "." in email.split("@")[-1]

# Global verification code store
stored_verification_code = {}

def send_verification_email(email):
    global stored_verification_code
    verification_code = str(random.randint(100000, 999999))
    stored_verification_code[email] = verification_code

    subject = "Email Verification Code"
    body = f"Your verification code is: {verification_code}"
    message = f"Subject: {subject}\n\n{body}"

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, email, message)
        server.quit()
        messagebox.showinfo("Verification Email Sent", f"A verification code has been sent to {email}.")
        return True
    except Exception as e:
        messagebox.showerror("Email Error", f"Failed to send verification email. {e}")
        return False

def verify_email():
    email = email_entry.get().strip()
    entered_code = verification_code_entry.get().strip()

    if email in stored_verification_code and entered_code == stored_verification_code[email]:
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("UPDATE user SET verified = 1 WHERE email = %s", (email,))
        db.commit()
        db.close()

        messagebox.showinfo("Email Verified", "Your email has been verified successfully!")
        verification_window.destroy()
    else:
        messagebox.showerror("Verification Failed", "Invalid verification code.")

def signup():
    username = signup_username_entry.get().strip()
    password = signup_password_entry.get().strip()
    email = email_entry.get().strip()

    if not username or not password or not email:
        messagebox.showerror("Signup Failed", "All fields are required.")
        return

    if not validate_email(email):
        messagebox.showerror("Signup Failed", "Invalid email format.")
        return

    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM user WHERE email = %s", (email,))
    if cursor.fetchone():
        messagebox.showerror("Signup Failed", "Email already exists.")
        db.close()
        return

    if send_verification_email(email):
        cursor.execute(
            "INSERT INTO user (username, email, password, verified, balance) VALUES (%s, %s, %s, 0, 5000.00)",
            (username, email, password)
        )
        db.commit()
        db.close()

        messagebox.showinfo("Signup Successful", "Account created! You received ₹5000 in your wallet.")
        open_verification_window(email)

def open_verification_window(email):
    global verification_window, verification_code_entry

    if 'verification_window' in globals() and verification_window.winfo_exists():
        verification_window.lift()
        return

    verification_window = Toplevel(root)
    verification_window.title("Email Verification")
    verification_window.geometry("300x150")
    verification_window.configure(bg="#1E1E1E")

    Label(verification_window, text=f"Enter the code sent to {email}", bg="#FFFFFF", fg="#333333", font=("Arial", 10)).pack(pady=5)
    verification_code_entry = Entry(verification_window, width=30)
    verification_code_entry.pack(pady=5)
    Button(verification_window, text="Verify", command=verify_email, bg="#FFFFFF", fg="#333333", font=("Arial", 10)).pack(pady=10)

def login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    db = connect_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM user WHERE username = %s AND password = %s", (username, password))
    user = cursor.fetchone()

    
    cursor.fetchall()  
    cursor.close()

    if user:
        if user["verified"]:
            user_id = user["user_id"]

            db = connect_db()
            cursor = db.cursor()

            
            cursor.execute("DELETE FROM logged_in_user")
            
            
            cursor.execute("INSERT INTO logged_in_user (user_id) VALUES (%s)", (user_id,))
            
            db.commit()
            db.close()

            messagebox.showinfo("Login Successful", f"Welcome {username}!")
            db.close()

            subprocess.Popen(["python", "E:\\IT College\\PROGRAMMING IN PYHTON(PRP)\\Mini Project\\home.py"])
            root.destroy()
        else:
            db.close()
            messagebox.showwarning("Email Not Verified", "Please verify your email before logging in.")
    else:
        db.close()
        messagebox.showerror("Login Failed", "Invalid username or password.")


def open_signup_window():
    global signup_window, signup_username_entry, signup_password_entry, email_entry

    signup_window = Toplevel()
    signup_window.title("Signup")
    signup_window.geometry("400x400")
    signup_window.configure(bg="#1E1E1E")

    frame = Frame(signup_window, bg="white", padx=60, pady=60)
    frame.place(relx=0.5, rely=0.5, anchor=CENTER)

    Label(frame, text="Create Account", font=("Arial", 16, "bold"), bg="white", fg="#333333").pack(pady=(0, 10))

    Label(frame, text="Username:", font=("Arial", 10), bg="white", fg="#333333").pack(anchor="w")
    signup_username_entry = Entry(frame, width=30, font=("Arial", 10), bg="#F0F0F0", fg="#333333")
    signup_username_entry.pack(pady=(0, 10))

    Label(frame, text="Email:", font=("Arial", 10), bg="white", fg="#333333").pack(anchor="w")
    email_entry = Entry(frame, width=30, font=("Arial", 10), bg="#F0F0F0", fg="#333333")
    email_entry.pack(pady=(0, 10))

    Label(frame, text="Password:", font=("Arial", 10), bg="white", fg="#333333").pack(anchor="w")
    signup_password_entry = Entry(frame, width=30, font=("Arial", 10), bg="#F0F0F0", fg="#333333", show="*")
    signup_password_entry.pack(pady=(0, 10))

    Button(frame, text="Signup", command=signup, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=20).pack(pady=(10, 5))
    Button(frame, text="Back", command=signup_window.destroy, bg="#2196F3", fg="white", font=("Arial", 12, "bold"), width=20).pack(pady=(10, 5))

def admin_login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if username == "admin" and password == "admin123":
        messagebox.showinfo("Admin Login Successful", "Welcome Admin!")
        subprocess.Popen(["python", os.path.abspath(r"E:\IT College\PROGRAMMING IN PYHTON(PRP)\Mini Project\admin_dashboard.py")])
        root.destroy()
    else:
        messagebox.showerror("Login Failed", "Invalid admin credentials.")


# Main Window GUI BUTTON 
root = Tk()
root.title("Login & Signup Page")
root.geometry("1000x950")
root.configure(bg="#1E1E1E")

bgframe = Frame(root, padx=5, pady=5, bg="#1E1E1E")
bgframe.pack(expand=True, pady=40)

inbgframe = Frame(bgframe, bg="#FFFFFF", padx=60, pady=60, width=400, height=300)
inbgframe.pack()

Label(inbgframe, text="Login", font=("Arial", 16, "bold"), bg="#FFFFFF", fg="#333333").pack(pady=(0, 10))

Label(inbgframe, text="Username:", font=("Arial", 12), bg="#FFFFFF", fg="#333333").pack(anchor="w")
username_entry = Entry(inbgframe, width=35, bg="#F0F0F0", fg="#333333")
username_entry.pack(pady=(0, 10))

Label(inbgframe, text="Password:", font=("Arial", 12), bg="#FFFFFF", fg="#333333").pack(anchor="w")
password_entry = Entry(inbgframe, width=35, show="*", bg="#F0F0F0", fg="#333333")
password_entry.pack(pady=(0, 5))

Button(inbgframe, text="Login", command=login, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=20).pack(pady=(10, 5))
Button(inbgframe, text="Create Account", command=open_signup_window, bg="#2196F3", fg="white", font=("Arial", 12, "bold"), width=20).pack(pady=(10, 5))
Button(inbgframe, text="Admin", command=admin_login, bg="#FF9800", fg="white", font=("Arial", 12, "bold"), width=20).pack(pady=(10, 5))


root.mainloop()
