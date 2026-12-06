import tkinter as tk
from tkinter import ttk, messagebox

class RestaurantOrderManagement:
    def __init__(self, root):
        self.root = root
        root.title("Restaurant Management App")
        root.geometry("800x600")

        self.menu = {
            "FRIES MEAL" : 2,
            "LUNCH MEAL" : 2,
            "BURGER MEAL" : 3,
            "PIZZA MEAL" : 4,
            "CHEESE BURGER" : 2.5,
            "DRINKS" : 1
        }
        self.rate = 92
        self.entries = {}

        frame = ttk.Frame(root, padding=20)
        frame.pack()

        ttk.Label(frame, text="Restaurant Order Manangement",
                  font=("Arial", 20, "bold")).pack(pady=10)

        for item, price in self.menu.items():
            row = ttk.Frame(frame)
            row.pack(pady=5)

            ttk.Label(row, text=f"{item} (${price})", width=25).pack(side="left")
            entry = ttk.Entry(row, width=8)
            entry.pack(side="left")
            self.entries[item] = entry

        self.curreny = tk.StringVar(value="USD")
        ttk.Combobox(frame, textvariable=self.curreny,
                    values=["USD", "INR"], state="readonly").pack(pady=10)
        ttk.Button(frame, text="Place Order",
                   command=self.place_order).pack(pady=10)

    def place_order(self):
        rate = self.rate if self.curreny.get() == "INR" else 1
        symbol = "₹" if rate == self.rate else "$"
        total = 0
        summary = "Order Summary: \n"

        try:
            for item, entry in self.entries.items():
                qty = int(entry.get() or 0)
                if qty < 0:
                    raise ValueError
                price = self.menu[item] * rate
                cost = qty * price
                total += cost

                if qty:
                    summary += f"{item}: {qty} x {symbol}{price} = {symbol}{cost}\n"

            if total:
                messagebox.showinfo("Order Placed",
                                    summary + f"\nTotal: {symbol}{total}")
            else:
                messagebox.showerror("Error", "Order at least one item.")
        except ValueError:
            messagebox.showerror("Error", "Enter valid positive quantites.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantOrderManagement(root)
    root.mainloop()