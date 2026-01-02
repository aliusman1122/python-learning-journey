import tkinter as tk
from tkinter import messagebox
import sqlite3
import datetime

# Menu dictionary
menu = {
    "pizza": 2.00,
    "popcorn": 6.00,
    "lemonmart": 2.00,
    "waterbottle": 1.00,
    "fries": 2.50,
    "gormet": 2.00,
    "cake": 4.00,
    "bubblegum": 2.00,
    "crumbs": 1.50,
}

cart = []
total = 0

# -------- Database Setup --------
conn = sqlite3.connect("orders.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    items TEXT,
    total REAL,
    date TEXT
)
""")
conn.commit()

# -------- Functions --------
def add_to_cart(item):
    global total
    cart.append(item)
    total += menu[item]
    cart_listbox.insert(tk.END, f"{item} - ${menu[item]:.2f}")
    total_label.config(text=f"Total: ${total:.2f}")

def checkout():
    global total, cart
    if not cart:
        messagebox.showwarning("Empty Cart", "Your cart is empty!")
        return
    
    # Save order in database
    items_str = ", ".join(cart)
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO orders (items, total, date) VALUES (?, ?, ?)",
                   (items_str, total, date))
    conn.commit()
    
    messagebox.showinfo("Checkout", f"Your total is ${total:.2f}\nOrder saved successfully!")
    
    # Reset cart
    cart = []
    total = 0
    cart_listbox.delete(0, tk.END)
    total_label.config(text="Total: $0.00")

# -------- GUI Window --------
root = tk.Tk()
root.title("Shopping Cart Program 🛒")
root.geometry("400x500")

# Title
title_label = tk.Label(root, text="🛒 Shopping Menu", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Menu Buttons
for item, price in menu.items():
    btn = tk.Button(root, text=f"{item} - ${price:.2f}", width=25,
                    command=lambda i=item: add_to_cart(i))
    btn.pack(pady=2)

# Cart Section
cart_label = tk.Label(root, text="\nYour Cart:", font=("Arial", 14, "bold"))
cart_label.pack()

cart_listbox = tk.Listbox(root, width=40, height=10)
cart_listbox.pack(pady=5)

total_label = tk.Label(root, text="Total: $0.00", font=("Arial", 12, "bold"))
total_label.pack(pady=10)

checkout_btn = tk.Button(root, text="Checkout", bg="green", fg="white", font=("Arial", 12),
                         command=checkout)
checkout_btn.pack(pady=10)

root.mainloop()

# close db connection when GUI is closed
conn.close()
