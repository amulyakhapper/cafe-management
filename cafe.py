
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("SHILPA's KITCHEN")
root.geometry("700x650")
root.configure(bg="#f5d3ed")

menu = {
    "Coffee": 40,
    "Tea": 20,
    "Burger": 80,
    "Pizza": 120,
    "Sandwich": 60,
    "French Fries": 70
}

quantities = {}

tk.Label(
    root,
    text="☕ SHILPA's KITCHEN",
    font=("Arial", 22, "bold"),
    bg="#235c20",
    fg="white",
    pady=15
).pack(fill="x")

tk.Label(
    root,
    text="MENU",
    font=("Arial", 18, "bold"),
    bg="#f5e6d3"
).pack(pady=10)

menu_frame = tk.Frame(root, bg="#f5e6d3")
menu_frame.pack()

for item, price in menu.items():
    row = tk.Frame(menu_frame, bg="#f5e6d3")
    row.pack(pady=5)

    tk.Label(
        row,
        text=f"{item} - ₹{price}",
        width=22,
        anchor="w",
        font=("Arial", 12),
        bg="#f5e6d3"
    ).pack(side="left")

    entry = tk.Entry(row, width=8)
    entry.insert(0, "0")
    entry.pack(side="left")

    quantities[item] = entry

receipt = tk.Text(root, height=12, width=65)
receipt.pack(pady=15)


def generate_bill():
    receipt.delete("1.0", tk.END)

    total = 0
    receipt.insert(tk.END, "         MY CAFE - CUSTOMER BILL\n")
    receipt.insert(tk.END, "-" * 45 + "\n")

    try:
        for item, price in menu.items():
            qty = int(quantities[item].get())

            if qty < 0:
                raise ValueError

            if qty > 0:
                amount = price * qty
                total += amount

                receipt.insert(
                    tk.END,
                    f"{item:20} {qty:3} x ₹{price:3} = ₹{amount}\n"
                )

        gst = total * 0.05
        final_total = total + gst

        receipt.insert(tk.END, "-" * 45 + "\n")
        receipt.insert(tk.END, f"Subtotal: ₹{total:.2f}\n")
        receipt.insert(tk.END, f"GST (5%): ₹{gst:.2f}\n")
        receipt.insert(tk.END, f"TOTAL: ₹{final_total:.2f}\n")
        receipt.insert(tk.END, "-" * 45 + "\n")
        receipt.insert(tk.END, "     Thank you! Visit Again!")

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid non-negative whole numbers."
        )


def clear_order():
    for entry in quantities.values():
        entry.delete(0, tk.END)
        entry.insert(0, "0")

    receipt.delete("1.0", tk.END)


button_frame = tk.Frame(root, bg="#f5e6d3")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="GENERATE BILL",
    command=generate_bill,
    bg="#287a46",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15
).pack(side="left", padx=10)

tk.Button(
    button_frame,
    text="CLEAR ORDER",
    command=clear_order,
    bg="#b83232",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15
).pack(side="left", padx=10)

root.mainloop()
