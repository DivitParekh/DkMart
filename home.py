from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import subprocess
import mysql.connector


def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password="", database="dkmart")


def get_user():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT user_id FROM logged_in_user LIMIT 1")
    result = cursor.fetchone()
    db.close()
    return result[0] if result else None


def fetch_products(category_id):
    db = connect_db()
    cursor = db.cursor(dictionary=True)
    query = "SELECT DISTINCT pid, product_name, image_url, price FROM products WHERE cid = %s"
    cursor.execute(query, (category_id,))
    products = cursor.fetchall()
    db.close()
    return products


def search_products():
    query = search_entry.get().strip()
    if not query:
        clothing()
        return

    db = connect_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT DISTINCT pid, product_name, image_url, price FROM products WHERE product_name LIKE %s", (f"%{query}%",))
    products_found = cursor.fetchall()
    db.close()

    for widget in product_frame.winfo_children():
        widget.destroy()

    if not products_found:
        Label(product_frame, text="No products found!", font=("Arial", 14, "bold"), fg="red", bg="#1E1E1E").grid(row=0, column=0, padx=20, pady=20)
        return

    row, col = 0, 0
    seen_products = set()
    for product in products_found:
        if product["pid"] in seen_products:
            continue
        seen_products.add(product["pid"])
        try:
            img = Image.open(product["image_url"]).resize((190, 190), Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(img)
        except:
            img = ImageTk.PhotoImage(Image.new("RGB", (190, 190), (200, 200, 200)))

        frame = Frame(product_frame, bg="white", padx=5, pady=5, relief=RIDGE, borderwidth=2)
        frame.grid(row=row, column=col, padx=10, pady=10)

        btn = Button(frame, image=img, bg="white", command=lambda p=product: show_product_details(p["pid"], p["product_name"], p["image_url"], p["price"]))
        btn.image = img
        btn.pack()

        Label(frame, text=product["product_name"], font=("Arial", 10), wraplength=150, justify="center", bg="white", fg="#333333").pack(pady=5)
        Label(frame, text=f"Price: ₹{product['price']}", font=("Arial", 10, "bold"), fg="green", bg="white").pack()

        col += 1
        if col > 5:
            col = 0
            row += 1

    product_frame.update_idletasks()
    win.configure(scrollregion=win.bbox("all"))


def products(category_id):
    for widget in product_frame.winfo_children():
        widget.destroy()

    seen_products = set()
    items = fetch_products(category_id)

    row, col = 0, 0
    for product in items:
        if product["pid"] in seen_products:
            continue
        seen_products.add(product["pid"])

        try:
            img = Image.open(product["image_url"]).resize((190, 190), Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(img)
        except:
            img = ImageTk.PhotoImage(Image.new("RGB", (190, 190), (200, 200, 200)))

        frame = Frame(product_frame, bg="white", padx=5, pady=5, relief=RIDGE, borderwidth=2)
        frame.grid(row=row, column=col, padx=10, pady=10)

        btn = Button(frame, image=img, bg="white", command=lambda p=product: show_product_details(p["pid"], p["product_name"], p["image_url"], p["price"]))
        btn.image = img
        btn.pack()

        Label(frame, text=product["product_name"], font=("Arial", 10), wraplength=150, justify="center", bg="white", fg="#333333").pack(pady=5)
        Label(frame, text=f"Price: ₹{product['price']}", font=("Arial", 10, "bold"), fg="green", bg="white").pack()

        col += 1
        if col > 5:
            col = 0
            row += 1

    product_frame.update_idletasks()
    win.configure(scrollregion=win.bbox("all"))


def show_product_details(product_id, product_name, image_url, price):
    details_window = Toplevel(root)
    details_window.title(product_name)
    details_window.geometry("400x500")
    details_window.configure(bg="#1E1E1E")
    try:
        img = Image.open(image_url).resize((250, 250), Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(img)
    except:
        img = ImageTk.PhotoImage(Image.new("RGB", (250, 250), (200, 200, 200)))
    frame = Frame(details_window, bg="white", padx=10, pady=10)
    frame.pack(pady=10, padx=10, fill=BOTH, expand=True)
    Label(frame, image=img, bg="white").pack(pady=10)
    Label(frame, text=product_name, font=("Arial", 14, "bold"), bg="white", fg="#333333").pack()
    Label(frame, text=f"Price: ₹{price}", font=("Arial", 12), fg="green", bg="white").pack()

    Button(frame, text="Add to Cart", command=lambda: (add_to_cart(product_id, product_name, price), details_window.destroy()), bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5).pack(pady=10)
    details_window.mainloop()


def add_to_cart(product_id, product_name, price):
    db = connect_db()
    cursor = db.cursor()
    user_id = get_user()
    cursor.execute("SELECT quantity FROM cart WHERE product_id = %s AND user_id = %s", (product_id, user_id))
    result = cursor.fetchone()
    if result:
        cursor.execute("UPDATE cart SET quantity = quantity + 1 WHERE product_id = %s AND user_id = %s", (product_id, user_id))
    else:
        cursor.execute("INSERT INTO cart (product_id, product_name, price, quantity, user_id) VALUES (%s, %s, %s, %s, %s)", (product_id, product_name, price, 1, user_id))

    db.commit()
    db.close()
    messagebox.showinfo("Cart", f"{product_name} added to cart!")




def view_cart():
    global total_price
    global cart_window
    cart_window = Toplevel(root)
    cart_window.title("Shopping Cart")
    cart_window.geometry("550x450")
    cart_window.configure(bg="white")

    Label(cart_window, text="Your Cart", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    db = connect_db()
    cursor = db.cursor()
    user_id = get_user()
    cursor.execute("SELECT id, product_name, price, quantity FROM cart WHERE user_id = %s", (user_id,))
    items = cursor.fetchall()
    db.close()

    if not items:
        Label(cart_window, text="Cart is empty!", font=("Arial", 12), bg="white", fg="red").pack()
        return

    total_price = 0
    button_refs = []  # Store reference to buttons for rebinding

    def update_qty(cart_id, action):
        db = connect_db()
        cursor = db.cursor()
        if action == "increase":
            cursor.execute("UPDATE cart SET quantity = quantity + 1 WHERE id = %s", (cart_id,))
        elif action == "decrease":
            cursor.execute("UPDATE cart SET quantity = quantity - 1 WHERE id = %s AND quantity > 1", (cart_id,))
        db.commit()
        db.close()
        cart_window.destroy()
        view_cart()

    def remove_item(cart_id):
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM cart WHERE id = %s", (cart_id,))
        db.commit()
        db.close()
        cart_window.destroy()
        view_cart()

    for cart_id, name, price, qty in items:
        frame = Frame(cart_window, bg="white")
        frame.pack(fill=X, padx=10, pady=5)

        Label(frame, text=name, font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0, sticky="w")
        Label(frame, text=f"₹{price} x {qty}", font=("Arial", 11), bg="white", fg="green").grid(row=0, column=1)

        inc_btn = Button(frame, text="+", width=2)
        dec_btn = Button(frame, text="-", width=2)
        rem_btn = Button(frame, text="Remove", fg="red")

        inc_btn.grid(row=0, column=2, padx=5)
        dec_btn.grid(row=0, column=3, padx=5)
        rem_btn.grid(row=0, column=4, padx=10)

        # Bind with parameters 
        inc_btn.config(command=lambda cid=cart_id: update_qty(cid, "increase"))
        dec_btn.config(command=lambda cid=cart_id: update_qty(cid, "decrease"))
        rem_btn.config(command=lambda cid=cart_id: remove_item(cid))

        total_price += price * qty

    Label(cart_window, text=f"Total: ₹{total_price}", font=("Arial", 13, "bold"), bg="white", fg="blue").pack(pady=10)
    Button(cart_window, text="Checkout", command=funtion, bg="#4CAF50", fg="white", font=("Arial", 12, "bold")).pack(pady=10)

def funtion():
    checkout(total_price)
    

def checkout(total_price):
    messagebox.showinfo("Checkout", "Redirecting to Payment Page...")
    subprocess.Popen(["python", os.path.abspath(r"E:\\IT College\\PROGRAMMING IN PYHTON(PRP)\\Mini Project\\Payment.py"), str(total_price)])
    root.destroy()
    return
    
        

def clothing():
    products(1)


def electronics():
    products(2)


def kitchen_home():
    products(3)


def logout_user():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM logged_in_user")
    db.commit()
    db.close()
    messagebox.showinfo("Logout", "You have been logged out successfully.")
    root.destroy()


# GUI
root = Tk()
root.title("DK-Mart - Product Display")
root.geometry("1250x700")
root.configure(bg="#1E1E1E")

top_frame = Frame(root, bg="white", height=50)
top_frame.pack(side=TOP, fill=X)

search_entry = Entry(top_frame, width=50, font=("Arial", 12))
search_entry.bind("<KeyRelease>", lambda event: search_products())
search_entry.pack(side=LEFT, padx=10, pady=10)

search_btn = Button(top_frame, text="Search", bg="orange", fg="white", font=("Arial", 10), command=search_products)
search_btn.pack(side=LEFT, padx=5)

logout_btn = Button(top_frame, text="Logout", command=logout_user, bg="orange", fg="black", font=("Arial", 10, "bold"))
logout_btn.pack(padx=20, side=RIGHT, anchor="ne", pady=10)

frame2 = Frame(root, bg="#1E1E1E")
frame2.pack(fill="both", expand=True)

fr2 = Frame(frame2, width=200, bg='white')
fr2.pack(side=LEFT, fill=Y)

Label(fr2, text="DK-Mart", bg='white', font=("Arial", 20, "bold"), fg="#333333").pack(pady=10)
Label(fr2, text="Categories", bg='white', font=("Arial", 12, "bold"), fg="#333333").pack(pady=10)

Button(fr2, text="Clothing", width=20, command=clothing, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=4)
Button(fr2, text="Electronics", width=20, command=electronics, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=4)
Button(fr2, text="Kitchen & Home", width=20, command=kitchen_home, bg="#4CAF50", fg="white", font=("Arial", 10, "bold")).pack(pady=4)
Button(fr2, text="View Cart", width=20, command=view_cart, bg="#2196F3", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

win = Canvas(frame2, bg="#1E1E1E")
scrollbar = Scrollbar(frame2, orient="vertical", command=win.yview)
win.configure(yscrollcommand=scrollbar.set)

product_frame = Frame(win, bg="#1E1E1E")
win.create_window((0, 0), window=product_frame, anchor="nw")

scrollbar.pack(side="right", fill="y")
win.pack(side="right", fill="both", expand=True)

clothing()
root.mainloop()
