from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import subprocess
import mysql.connector

def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password="", database="dkmart")
def fetch_products(category_id):
    db = connect_db()
    cursor = db.cursor(dictionary=True)
    query = "SELECT DISTINCT pid, product_name, image_url, price FROM products WHERE cid = %s LIMIT 35"
    cursor.execute(query, (category_id,))
    products = cursor.fetchall()
    db.close()
    return products



def add_to_cart(product_id, product_name, price):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT quantity FROM cart WHERE product_id = %s", (product_id,))
    result = cursor.fetchone()
    if result:
        cursor.execute("UPDATE cart SET quantity = quantity + 1 WHERE product_id = %s", (product_id,))
    else:
        cursor.execute("INSERT INTO cart (product_id, product_name, price, quantity) VALUES (%s, %s, %s, 1)", (product_id, product_name, price))
    db.commit()
    db.close()
    messagebox.showinfo("Cart", f"{product_name} added to cart!")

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
    Button(frame, text="Add to Cart", command=lambda: (add_to_cart(product_id, product_name, price), details_window.destroy()),
           bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5, relief=FLAT).pack(pady=10)
    details_window.mainloop()

def products(category_id):
    for widget in product_frame.winfo_children():
        widget.destroy()  # Clear previous products

    seen_products = set()  # Track already displayed products
    items = fetch_products(category_id)

    row, col = 0, 0
    for product in items:
        if product["pid"] in seen_products:
            continue  # Skip if product already displayed

        seen_products.add(product["pid"])  # Add to seen set

        try:
            img = Image.open(product["image_url"]).resize((190, 190), Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(img)
        except:
            img = ImageTk.PhotoImage(Image.new("RGB", (190, 190), (200, 200, 200)))

        frame = Frame(product_frame, bg="white", padx=5, pady=5, relief=RIDGE, borderwidth=2)
        frame.grid(row=row, column=col, padx=10, pady=10)

        btn = Button(frame, image=img, bg="white", relief=FLAT, command=lambda p=product: show_product_details(p["pid"], p["product_name"], p["image_url"], p["price"]))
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



def view_cart():
    cart_window = Toplevel(root)
    cart_window.title("Shopping Cart")
    cart_window.geometry("500x400")
    cart_window.configure(bg="#1E1E1E")
    frame = Frame(cart_window, bg="white", padx=20, pady=20)
    frame.pack(pady=10, padx=10, fill=BOTH, expand=True)
    Label(frame, text="Shopping Cart", font=("Arial", 14, "bold"), bg="white", fg="#333333").pack(pady=10)

def checkout(total_price):
    messagebox.showinfo("Checkout", "Redirecting to Payment Page...")
    subprocess.run(["python", "E:\\IT College\\PROGRAMMING IN PYHTON(PRP)\\Mini Project\\Payment.py", str(total_price)])

def clothing():
    products(1)

def electronics():
    products(2)

def kitchen_home():
    products(3)

root = Tk()
root.title("DK-Mart - Product Display")
root.geometry("1250x700")
root.configure(bg="#1E1E1E")


frame2 = Frame(root, bg="#1E1E1E")
frame2.pack(fill="both", expand=True)
fr2 = Frame(frame2, width=200, bg='white')
fr2.pack(side=LEFT, fill=Y)
Label(fr2, text="DK-Mart", bg='white', font=("Arial", 20, "bold"), fg="#333333").pack(pady=10)

Label(fr2, text="Categories", bg='white', font=("Arial", 12, "bold"), fg="#333333").pack(pady=10)
Button(fr2, text="Clothing", width=20, command=clothing, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), relief=FLAT).pack(pady=4)
Button(fr2, text="Electronics", width=20, command=electronics, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), relief=FLAT).pack(pady=4)
Button(fr2, text="Kitchen & Home", width=20, command=kitchen_home, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), relief=FLAT).pack(pady=4)
Button(fr2, text="View Cart", width=20, command=view_cart, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), relief=FLAT).pack(pady=10)

win = Canvas(frame2, bg="#1E1E1E")
scrollbar = Scrollbar(frame2, orient="vertical", command=win.yview)
win.configure(yscrollcommand=scrollbar.set)
product_frame = Frame(win, bg="#1E1E1E")
win.create_window((0, 0), window=product_frame, anchor="nw")
scrollbar.pack(side="right", fill="y")
win.pack(side="right", fill="both", expand=True)
clothing()
root.mainloop()
