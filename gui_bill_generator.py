import tkinter as tk
from tkinter import messagebox, filedialog
from bill_generator import MenuItem, Bill, generate_bill_pdf

class BillGeneratorGUI:
    def __init__(self, master):
        self.master = master
        master.title("Restaurant Bill Generator")

        # Customer Name Input
        self.customer_name_label = tk.Label(master, text="Customer Name:")
        self.customer_name_label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.customer_name_entry = tk.Entry(master)
        self.customer_name_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        # Menu Item Input
        self.item_name_label = tk.Label(master, text="Item Name:")
        self.item_name_label.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.item_name_entry = tk.Entry(master)
        self.item_name_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        self.item_price_label = tk.Label(master, text="Item Price:")
        self.item_price_label.grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.item_price_entry = tk.Entry(master)
        self.item_price_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

        self.item_quantity_label = tk.Label(master, text="Quantity:")
        self.item_quantity_label.grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.item_quantity_entry = tk.Entry(master)
        self.item_quantity_entry.grid(row=3, column=1, padx=5, pady=5, sticky="ew")

        self.add_item_button = tk.Button(master, text="Add Item", command=self.add_item)
        self.add_item_button.grid(row=4, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        # Added items display
        self.items_list_label = tk.Label(master, text="Added Items:")
        self.items_list_label.grid(row=5, column=0, padx=5, pady=5, sticky="w")
        self.items_listbox = tk.Listbox(master, height=10)
        self.items_listbox.grid(row=6, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        self.generate_bill_button = tk.Button(master, text="Generate Bill", command=self.generate_bill)
        self.generate_bill_button.grid(row=7, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        self.clear_bill_button = tk.Button(master, text="Clear Bill", command=self.clear_bill)
        self.clear_bill_button.grid(row=8, column=0, columnspan=2, padx=5, pady=5, sticky="ew")

        self.added_items = [] # To store (MenuItem, quantity) tuples

    def add_item(self):
        item_name = self.item_name_entry.get()
        item_price_str = self.item_price_entry.get()
        item_quantity_str = self.item_quantity_entry.get()

        if not item_name or not item_price_str or not item_quantity_str:
            messagebox.showerror("Input Error", "Please fill in all item fields.")
            return

        try:
            item_price = float(item_price_str)
            item_quantity = int(item_quantity_str)
            if item_price <= 0 or item_quantity <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Input Error", "Price must be a positive number and Quantity must be a positive integer.")
            return

        menu_item = MenuItem(item_name, item_price)
        self.added_items.append((menu_item, item_quantity))
        self.items_listbox.insert(tk.END, f"{item_name} (x{item_quantity}) - ${item_price * item_quantity:.2f}")

        # Clear item input fields
        self.item_name_entry.delete(0, tk.END)
        self.item_price_entry.delete(0, tk.END)
        self.item_quantity_entry.delete(0, tk.END)

    def generate_bill(self):
        customer_name = self.customer_name_entry.get()
        if not customer_name:
            messagebox.showerror("Input Error", "Please enter customer name.")
            return
        if not self.added_items:
            messagebox.showerror("Input Error", "Please add items to the bill.")
            return

        bill = Bill(customer_name, self.added_items)
        bill.calculate_totals()

        filename = filedialog.asksaveasfilename(defaultextension=".pdf",
                                                initialfile=f"{customer_name.replace(' ', '_')}_bill.pdf",
                                                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")])
        if filename:
            try:
                generate_bill_pdf(bill, filename)
                messagebox.showinfo("Bill Generation", f"Bill generated successfully: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to generate bill: {e}")

    def clear_bill(self):
        self.customer_name_entry.delete(0, tk.END)
        self.item_name_entry.delete(0, tk.END)
        self.item_price_entry.delete(0, tk.END)
        self.item_quantity_entry.delete(0, tk.END)
        self.items_listbox.delete(0, tk.END)
        self.added_items = []
        messagebox.showinfo("Clear Bill", "Bill cleared successfully.")

if __name__ == "__main__":
    root = tk.Tk()
    app = BillGeneratorGUI(root)
    root.mainloop()


