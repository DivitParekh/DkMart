from tkinter import *
from tkinter import messagebox
import mysql.connector

# database connection
def connect_db():
    return mysql.connector.connect(host="localhost", user="root", password="", database="dkmart")

# Function for  saving  Product
def save_product():
        name = name_entry.get().strip()
        price = price_entry.get().strip()
        stock = stock_entry.get().strip()
        category = category_entry.get().strip()

        if not name or not price or not stock or not category:
            messagebox.showerror("Error", "All fields are required!")
            return

        db = connect_db()
        cursor = db.cursor()

        # to check if product already existing or not 
        cursor.execute("SELECT pid FROM products WHERE product_name = %s AND price = %s AND cid = %s", 
                    (name, price, category))
        existing_product = cursor.fetchone()

        if existing_product:
            messagebox.showerror("Error", "Product already exists!")
        else:
            try:
                cursor.execute(
                    "INSERT INTO products (product_name, price, stock, CID) VALUES (%s, %s, %s, %s)",
                    (name, price, stock, category)
                )
                db.commit()
                messagebox.showinfo("Success", "Product added successfully!")
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Error: {err}")
        
        db.close()

# function for adding product
def add_product():
    global add_window, name_entry, price_entry, stock_entry, category_entry
    add_window = Toplevel(admin_root)
    add_window.title("Add Product")
    add_window.geometry("350x350")
    add_window.config(bg="#0D1B2A")

    Label(add_window, text="Add Product", font=("Arial", 16, "bold"), fg="white", bg="#0D1B2A").pack(pady=10)

    Label(add_window, text="Product Name:", fg="white", bg="#0D1B2A").pack(anchor="w", padx=20)
    name_entry = Entry(add_window, width=30)
    name_entry.pack(pady=5)

    Label(add_window, text="Price:", fg="white", bg="#0D1B2A").pack(anchor="w", padx=20)
    price_entry = Entry(add_window, width=30)
    price_entry.pack(pady=5)

    Label(add_window, text="Stock:", fg="white", bg="#0D1B2A").pack(anchor="w", padx=20)
    stock_entry = Entry(add_window, width=30)
    stock_entry.pack(pady=5)

    Label(add_window, text="Category ID (CID):", fg="white", bg="#0D1B2A").pack(anchor="w", padx=20)
    category_entry = Entry(add_window, width=30)
    category_entry.pack(pady=5)

    Button1 = Button(add_window, text="Add Product", command=save_product, bg="red", fg="white", width=15).pack(pady=20)


# function for  Removing product
def remove_product():
    def delete_product():
        pid = pid_entry.get().strip()

        if not pid:
            messagebox.showerror("Error", "Product ID is required!")
            return

        db = connect_db()
        cursor = db.cursor()

        cursor.execute("SELECT PID FROM products WHERE PID = %s", (pid,))
        product = cursor.fetchone()

        if not product:
            messagebox.showerror("Error", f"Product ID {pid} does not exist!")
            db.close()
            return

        if messagebox.askyesno("Confirm", f"Delete Product ID {pid}?"):
            cursor.execute("DELETE FROM products WHERE PID = %s", (pid,))
            db.commit()
            messagebox.showinfo("Success", f"Product ID {pid} removed!")
            remove_window.destroy()

        db.close()

    remove_window = Toplevel(admin_root)
    remove_window.title("Remove Product")
    remove_window.geometry("300x150")
    remove_window.config(bg="#0D1B2A")

    Label(remove_window, text="Enter Product ID (PID):", fg="white", bg="#0D1B2A").pack(pady=5)
    pid_entry = Entry(remove_window, width=30)
    pid_entry.pack(pady=5)

    Button(remove_window, text="Remove", command=delete_product, bg="red", fg="white", width=15).pack(pady=10)


def view_products():
    view_window = Toplevel(admin_root)
    view_window.title("Product List")
    view_window.geometry("500x400")
    view_window.config(bg="#0D1B2A")

    Label(view_window, text="Product List", font=("Arial", 16, "bold"), fg="white", bg="#0D1B2A").pack(pady=10)

    # Frame for Scrollable
    frame = Frame(view_window, bg="white")
    frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

    canvas = Canvas(frame, bg="white")
    scrollbar = Scrollbar(frame, orient=VERTICAL, command=canvas.yview)
    product_frame = Frame(canvas, bg="white")

    product_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=product_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Fetch unique products from database
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT DISTINCT product_name, price, stock, CID FROM products")  
    products = cursor.fetchall()
    db.close()

    # Display products
    for product in products:
        Label(product_frame, text=f"Name: {product[0]}, Price: {product[1]}, Stock: {product[2]}, CID: {product[3]}",
              font=("Arial", 10), bg="white", anchor="w").pack(fill=X, padx=10, pady=2)

# Add this button in the Admin Dashboard to open View Products window




# Function to Manage Users
def manage_users():
    users_window = Toplevel(admin_root)
    users_window.title("Manage Users")
    users_window.geometry("500x400")
    users_window.config(bg="#0D1B2A")

    Label(users_window, text="Users List", font=("Arial", 16, "bold"), fg="white", bg="#0D1B2A").pack(pady=10)

    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT user_id, username, email FROM user")
    users = cursor.fetchall()
    db.close()

    frame = Frame(users_window, bg="white", padx=10, pady=10)
    frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

    for user in users:
        Label(frame, text=f"ID: {user[0]}, Name: {user[1]}, Email: {user[2]}",
              font=("Arial", 10), bg="white", anchor="w").pack(fill=X, padx=10, pady=2)

# Admin Dashboard GUI
admin_root = Tk()
admin_root.title("Admin Dashboard")
admin_root.geometry("450x400")
admin_root.config(bg="#0D1B2A")

Label(admin_root, text="Admin Dashboard", font=("Arial", 20, "bold"), fg="white", bg="#0D1B2A").pack(pady=20)

Button(admin_root, text="Add Products", command=add_product, font=("Arial", 12, "bold"), bg="white", fg="black", width=20, height=2).pack(pady=10)
Button(admin_root, text="Remove Product", command=remove_product, font=("Arial", 12, "bold"), bg="white", fg="black", width=20, height=2).pack(pady=10)
Button(admin_root, text="View Products", command=view_products, font=("Arial", 12, "bold"), bg="white", fg="black", width=20, height=2).pack(pady=10)
Button(admin_root, text="Manage Users", command=manage_users, font=("Arial", 12, "bold"), bg="white", fg="black", width=20, height=2).pack(pady=10)
Button(admin_root, text="Logout", command=admin_root.destroy, font=("Arial", 12, "bold"), bg="red", fg="white", width=20, height=2).pack(pady=20)

admin_root.mainloop()
