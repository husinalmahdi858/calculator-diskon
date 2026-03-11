import tkinter as tk
from tkinter import messagebox


def format_rupiah(number):
    return "Rp {:,.0f}".format(number).replace(",", ".")


def calculate_discount():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())

        if price < 0:
            messagebox.showerror("Error", "Price can't be negative number")
            return

        discount_amount = price * discount / 100
        final_price = price - discount_amount

        result_label.config(
            text=f"Discount: {format_rupiah(discount_amount)}\nFinal Price: {format_rupiah(final_price)}"
        )

    except:
        messagebox.showerror("Error", "Please enter valid numbers")


# Window
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("300x400")

# Title
title = tk.Label(root, text="Discount Calculator", font=("Arial", 16))
title.pack(pady=10)

# Price input
tk.Label(root, text="Original Price").pack()
entry_price = tk.Entry(root)
entry_price.pack(pady=5)

# Discount input
tk.Label(root, text="Discount (%)").pack()
entry_discount = tk.Scale(root, from_=0, to=100, orient="horizontal")
entry_discount.pack(pady=5)

# Button
calc_button = tk.Button(root, text="Calculate", command=calculate_discount)
calc_button.pack(pady=10)

# Result
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Run app
root.mainloop()
