import mysql.connector
from tkinter import *
from tkinter import messagebox
from invoice import generate_pdf_bill, send_email_with_pdf


def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password="", database="dkmart")

def fetch_cart_items():
    user_id = get_logged_in_user_id()
    if not user_id:
        return []
    
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT product_name, price, quantity FROM cart WHERE user_id = %s", (user_id,))
    cart_items = cursor.fetchall()
    db.close()
    return cart_items


def calculate_total():
    cart_items = fetch_cart_items()
    return sum(price * quantity for _, price, quantity in cart_items)

def login_user(user_id):
    db = connect_db()
    cursor = db.cursor()


    cursor.execute("DELETE FROM logged_in_user")


    cursor.execute("INSERT INTO logged_in_user (user_id) VALUES (%s)", (user_id,))
    
    db.commit()
    db.close()

def get_logged_in_user_id():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT user_id FROM logged_in_user LIMIT 1")
    result = cursor.fetchone()
    db.close()
    return result[0] if result else None


def get_wallet_balance():
    user_id = get_logged_in_user_id()
    if user_id is not None:
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT balance FROM user WHERE user_id = %s", (user_id,))
        result = cursor.fetchone()
        db.close()
        return result[0] if result else 0
    return 0

def get_balance(user_id):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT balance FROM user WHERE user_id = %s", (user_id,))
    result = cursor.fetchone()
    db.close()
    return result[0] if result else 0




def update_wallet_balance(amount_to_add):
    user_id = get_logged_in_user_id()
    if not user_id:
        return
    db = connect_db()
    cursor = db.cursor()
    # Add amount to existing balance
    cursor.execute("UPDATE user SET balance = balance + %s WHERE user_id = %s", (amount_to_add, user_id))
    db.commit()
    db.close()




def open_wallet_window():
    wallet_window = Toplevel(root)
    wallet_window.title("Wallet")
    wallet_window.geometry("350x250")
    wallet_window.config(bg="#1E1E1E")

    Label(wallet_window, text="Wallet Balance", font=("Arial", 14, "bold"), fg="white", bg="#1E1E1E").grid(row=0, column=0, columnspan=2, pady=10)

    balance_var = StringVar()
    balance_label = Label(wallet_window, text="", font=("Arial", 12), fg="yellow", bg="#1E1E1E")
    balance_label.grid(row=1, column=0, columnspan=2)

    def load_balance():
        user_id = get_logged_in_user_id()
        if not user_id:
            balance_var.set("No user logged in.")
            return
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT balance FROM user WHERE user_id = %s", (user_id,))
        result = cursor.fetchone()
        db.close()
        if result:
            balance_var.set(f"₹{result[0]}")
        else:
            balance_var.set("₹5000 (Default)")

        balance_label.config(text=balance_var.get())

    load_balance()

    Label(wallet_window, text="Add Money", font=("Arial", 12, "bold"), fg="white", bg="#1E1E1E").grid(row=2, column=0, columnspan=2, pady=10)

    amount_entry = Entry(wallet_window, width=15)
    amount_entry.grid(row=3, column=0, padx=5, pady=5)

    def add_money():
        user_id = get_logged_in_user_id()
        if not user_id:
            messagebox.showerror("Error", "No user is logged in!")
            return

        amount = amount_entry.get().strip()
        if not amount.isdigit() or int(amount) <= 0:
            messagebox.showerror("Error", "Enter a valid amount!")
            return

        amount = int(amount)

        update_wallet_balance(amount)  # Just pass the amount to add

        new_balance = get_balance(user_id)  # Get updated balance
        messagebox.showinfo("Success", f"₹{amount} added! New Balance: ₹{new_balance}")
        amount_entry.delete(0, END)
        load_balance()



    Button(wallet_window, text="Add", command=add_money, bg="#28A745", fg="white", width=10).grid(row=4, column=0, padx=5, pady=5)
    Button(wallet_window, text="Refresh", command=load_balance, bg="#007BFF", fg="white", width=10).grid(row=5, column=0, columnspan=2, pady=10)
    Button(wallet_window, text="Exit", command=wallet_window.destroy, bg="red", fg="white", width=10).grid(row=6, column=0, columnspan=2, pady=5)


def process_payment():
    global payment_method_var, name_entry, address_entry, phone_entry
    user_id = get_logged_in_user_id()
    if not user_id:
        messagebox.showerror("Error", "User not logged in")
        return

    payment_method = payment_method_var.get()
    full_name = name_entry.get().strip()
    address = address_entry.get().strip()
    phone = phone_entry.get().strip()
    total_price = calculate_total()

    if total_price == 0:
        messagebox.showwarning("Cart Empty", "Your cart is empty!")
        return

    if not payment_method or not full_name or not address or not phone:
        messagebox.showwarning("Missing Info", "Fill all the details!")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror("Invalid Phone", "Phone number must be 10 digits.")
        return

    db = connect_db()
    cursor = db.cursor()

    if payment_method == "Wallet":
        balance = get_balance(user_id)
        if balance < total_price:
            messagebox.showerror("Failed", "Not enough wallet balance.")
            db.close()
            return
        update_wallet_balance(-total_price)

    cursor.execute("INSERT INTO payments (total_amount, payment_method, full_name, address, phone) VALUES (%s, %s, %s, %s, %s)", 
                   (total_price, payment_method, full_name, address, phone))

    cursor.execute("SELECT product_name, price, quantity FROM cart WHERE user_id = %s", (user_id,))
    purchased_items = cursor.fetchall()

    cursor.execute("SELECT email FROM user WHERE user_id = %s", (user_id,))
    result = cursor.fetchone()
    user_email = result[0] if result else None

    if user_email:
        from invoice import generate_pdf_bill, send_email_with_pdf
        user_details = {
            "name": full_name,
            "address": address,
            "phone": phone
        }
        pdf_path = generate_pdf_bill(user_id, user_details, purchased_items, total_price)
        send_email_with_pdf(user_email, pdf_path)

    cursor.execute("DELETE FROM cart WHERE user_id = %s", (user_id,))
    db.commit()
    db.close()

    messagebox.showinfo("Success", f"Paid ₹{total_price} via {payment_method}")
    payment_window.destroy()


def show_payment_window():
    global payment_window, payment_method_var, name_entry, address_entry, phone_entry, wallet_entry

    payment_window = Toplevel(root)
    payment_window.title("Payment")
    payment_window.geometry("500x600")
    payment_window.config(bg="#1E1E1E")

    Label(payment_window, text="Payment", font=("Arial", 18, "bold"), fg="white", bg="#1E1E1E").pack(pady=10)

    total_price = calculate_total()
    Label(payment_window, text=f"Total Amount: ₹{total_price}", font=("Arial", 14, "bold"), fg="black", bg="white", padx=10, pady=5, relief=SOLID).pack(pady=10)

    Label(payment_window, text="Enter Personal Details", font=("Arial", 12, "bold"), fg="white", bg="#1E1E1E").pack(pady=5)

    frame_details = Frame(payment_window, bg="#1E1E1E")
    frame_details.pack(pady=5)

    Label(frame_details, text="Full Name:", fg="white", bg="#1E1E1E").grid(row=0, column=0, sticky="w", padx=10, pady=2)
    name_entry = Entry(frame_details, width=40)
    name_entry.grid(row=0, column=1, padx=10, pady=2)

    Label(frame_details, text="Address:", fg="white", bg="#1E1E1E").grid(row=1, column=0, sticky="w", padx=10, pady=2)
    address_entry = Entry(frame_details, width=40)
    address_entry.grid(row=1, column=1, padx=10, pady=2)

    Label(frame_details, text="Phone Number:", fg="white", bg="#1E1E1E").grid(row=2, column=0, sticky="w", padx=10, pady=2)
    phone_entry = Entry(frame_details, width=40)
    phone_entry.grid(row=2, column=1, padx=10, pady=2)

    Label(payment_window, text="Choose Payment Method", font=("Arial", 12, "bold"), fg="white", bg="#1E1E1E").pack(pady=5)
    
    payment_method_var = StringVar()
    payment_method_var.set("")  # Default: No selection

    frame_methods = Frame(payment_window, bg="#1E1E1E")
    frame_methods.pack(pady=5)

    Radiobutton(frame_methods, text="Credit/Debit Card", variable=payment_method_var, value="Credit/Debit Card", bg="#1E1E1E", fg="white", selectcolor="#444").pack(anchor="w", padx=20)
    Radiobutton(frame_methods, text="UPI", variable=payment_method_var, value="UPI", bg="#1E1E1E", fg="white", selectcolor="#444").pack(anchor="w", padx=20)
    Radiobutton(frame_methods, text="PayPal", variable=payment_method_var, value="PayPal", bg="#1E1E1E", fg="white", selectcolor="#444").pack(anchor="w", padx=20)
    Radiobutton(frame_methods, text="Wallet", variable=payment_method_var, value="Wallet", bg="#1E1E1E", fg="white", selectcolor="#444").pack(anchor="w", padx=20)

   

    Button(payment_window, text="Pay", command=process_payment, font=("Arial", 12, "bold"), bg="#28A745", fg="white", width=20).pack(pady=10)
    Button(payment_window, text="Cancel", command=payment_window.destroy, font=("Arial", 12, "bold"), bg="red", fg="white", width=20).pack(pady=5)

def logout_user():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM logged_in_user")
    db.commit()
    db.close()
    messagebox.showinfo("Logout", "You have been logged out successfully.")
    root.destroy() 
# Main Window
root = Tk()
root.title("Shopping App")
root.geometry("500x400")
root.config(bg="#0D1B2A")

Label(root, text="Welcome to DK-Mart", font=("Arial", 18, "bold"), fg="white", bg="#0D1B2A").pack(pady=20)

Button(root, text="Proceed to Payment", command=show_payment_window, font=("Arial", 12, "bold"), bg="white", fg="black", width=20, height=2).pack(pady=10)
Button(root, text="Add Money to Wallet", command=open_wallet_window, font=("Arial", 12, "bold"), bg="white", fg="black", width=20, height=2).pack(pady=10)
Button(root, text="Exit", command=root.destroy, font=("Arial", 12, "bold"), bg="red", fg="black", width=20, height=2).pack(pady=10)
Button(root, text="Logout", command=logout_user, font=("Arial", 12, "bold"), bg="#FFC107", fg="black", width=20, height=2).pack(pady=10)



root.mainloop()
