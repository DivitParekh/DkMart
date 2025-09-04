import pandas as pd
import mysql.connector

# Database connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # XAMPP default user
        password="",  # Default password is empty
        database="dkmart"
    )

# Load cleaned Excel file
def load_excel(file_path):
    try:
        df = pd.read_excel(file_path, sheet_name="Sheet1")  # Adjust sheet name if needed
        return df  # Keep 'product_name' as is
    except Exception as e:
        print(f"❌ Error loading Excel file: {e}")
        return None

# Insert data into MySQL
def insert_products(df):
    conn = connect_db()
    cursor = conn.cursor()

    # Ensure MySQL table columns match the Excel columns
    query = "INSERT INTO Products (cid, scid, product_name, image_url, price) VALUES (%s, %s, %s, %s, %s)"

    for _, row in df.iterrows():
        try:
            cursor.execute(query, (row["cid"], row["scid"], row["product_name"], row["image_url"], row["price"]))
        except Exception as e:
            print(f"⚠️ Error inserting row {row.to_dict()}: {e}")

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Products inserted successfully!")

if __name__ == "__main__":
    file_path = r"E:\IT College\PROGRAMMING IN PYHTON(PRP)\Mini Project\products.xlsx"  # Ensure the cleaned file is in the correct path
    df = load_excel(file_path)

    if df is not None:
        print("📄 Preview of Data:")
        print(df.head())  # Print first few rows before inserting
        insert_products(df)