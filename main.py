#Billing system

import tkinter as tk
from tkinter import ttk


# ---------- Colors ----------
BG = "#F3F6FB"
CARD = "#FFFFFF"
NAVY = "#172B4D"
BLUE = "#2F6FED"
TEXT = "#24324A"
MUTED = "#68778D"
BORDER = "#DCE3EF"


# ---------- Window ----------
window = tk.Tk()
window.title("Billing System")
window.geometry("920x620")
window.minsize(820, 540)
window.configure(bg=BG)
window.grid_rowconfigure(1, weight=1)
window.grid_columnconfigure(0, weight=1)


# ---------- Functions ----------
def is_number_input(value):
    """Allow digits and one decimal point."""
    if value == "":
        return True
    if value.count(".") > 1:
        return False
    return all(character.isdigit() or character == "." for character in value)


number_validator = (window.register(is_number_input), "%P")


def calculate_total():
    try:
        quantity = float(quantity_text.get())
        price = float(price_text.get())
        total_text.set(f"{quantity * price:.2f}")
        status_text.set("")
    except ValueError:
        total_text.set("")
        status_text.set("Enter a valid quantity and price.")


def update_grand_total():
    grand_total = 0.0

    for row in table.get_children():
        total_value = table.item(row, "values")[3]
        grand_total += float(total_value.replace("₹", ""))

    grand_total_label.config(text=f"₹{grand_total:.2f}")


def add_item():
    item_name = item_text.get().strip()

    try:
        quantity = float(quantity_text.get())
        price = float(price_text.get())
    except ValueError:
        status_text.set("Enter a valid quantity and price.")
        return

    if not item_name:
        status_text.set("Enter an item name.")
        item_text.focus_set()
        return

    total = quantity * price

    table.insert(
        "",
        "end",
        values=(item_name, f"{quantity:g}", f"₹{price:.2f}", f"₹{total:.2f}")
    )

    update_grand_total()
    clear_inputs()
    status_text.set("Item added to the bill.")


def clear_inputs():
    item_text.delete(0, tk.END)
    quantity_text.delete(0, tk.END)
    price_text.delete(0, tk.END)
    total_text.set("")
    item_text.focus_set()


def remove_selected():
    selected_rows = table.selection()

    if not selected_rows:
        status_text.set("Select an item to remove.")
        return

    for row in selected_rows:
        table.delete(row)

    update_grand_total()
    status_text.set("Selected item removed.")


# ---------- Table styling ----------
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Billing.Treeview",
    background=CARD,
    foreground=TEXT,
    fieldbackground=CARD,
    rowheight=34,
    font=("Arial", 10),
    borderwidth=0
)
style.configure(
    "Billing.Treeview.Heading",
    background="#EAF0FA",
    foreground=NAVY,
    font=("Arial", 10, "bold"),
    padding=10,
    borderwidth=0
)
style.map("Billing.Treeview", background=[("selected", "#D9E6FF")])


# ---------- Header ----------
header = tk.Frame(window, bg=NAVY, height=90)
header.grid(row=0, column=0, sticky="ew")
header.grid_propagate(False)

tk.Label(
    header,
    text="BILLING SYSTEM",
    font=("Arial", 22, "bold"),
    bg=NAVY,
    fg="white"
).pack(anchor="w", padx=28, pady=(16, 2))

tk.Label(
    header,
    text="Add items and calculate your bill",
    font=("Arial", 10),
    bg=NAVY,
    fg="#C5D3EA"
).pack(anchor="w", padx=30)


# ---------- Main area ----------
main = tk.Frame(window, bg=BG)
main.grid(row=1, column=0, sticky="nsew", padx=24, pady=16)
main.grid_columnconfigure(0, weight=1)
main.grid_rowconfigure(1, weight=1)

# Entry card
entry_card = tk.Frame(
    main,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1
)
entry_card.grid(row=0, column=0, sticky="ew")
entry_card.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="fields")

tk.Label(
    entry_card,
    text="ITEM DETAILS",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=MUTED
).grid(row=0, column=0, columnspan=4, sticky="w", padx=16, pady=(14, 10))

for column, label in enumerate(("Item name", "Quantity", "Price", "Total")):
    tk.Label(
        entry_card,
        text=label,
        font=("Arial", 10, "bold"),
        bg=CARD,
        fg=TEXT
    ).grid(row=1, column=column, sticky="w", padx=8, pady=(0, 5))

item_text = tk.Entry(entry_card, font=("Arial", 11), relief="solid", bd=1)
item_text.grid(row=2, column=0, sticky="ew", padx=8, ipady=6)

quantity_text = tk.Entry(
    entry_card,
    font=("Arial", 11),
    justify="right",
    relief="solid",
    bd=1,
    validate="key",
    validatecommand=number_validator
)
quantity_text.grid(row=2, column=1, sticky="ew", padx=8, ipady=6)

price_text = tk.Entry(
    entry_card,
    font=("Arial", 11),
    justify="right",
    relief="solid",
    bd=1,
    validate="key",
    validatecommand=number_validator
)
price_text.grid(row=2, column=2, sticky="ew", padx=8, ipady=6)

total_text = tk.StringVar()
total_entry = tk.Entry(
    entry_card,
    textvariable=total_text,
    font=("Arial", 11, "bold"),
    justify="right",
    state="readonly",
    readonlybackground="#F0F4FA",
    relief="solid",
    bd=1
)
total_entry.grid(row=2, column=3, sticky="ew", padx=8, ipady=6)

button_row = tk.Frame(entry_card, bg=CARD)
button_row.grid(row=3, column=0, columnspan=4, sticky="w", padx=8, pady=12)

tk.Button(
    button_row,
    text="Calculate total",
    command=calculate_total,
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg="white",
    activebackground="#2458C5",
    activeforeground="white",
    relief="flat",
    padx=14,
    pady=7,
    cursor="hand2"
).pack(side="left", padx=(0, 8))

tk.Button(
    button_row,
    text="Add to bill",
    command=add_item,
    font=("Arial", 10, "bold"),
    bg=BLUE,
    fg="white",
    activebackground="#2458C5",
    activeforeground="white",
    relief="flat",
    padx=14,
    pady=7,
    cursor="hand2"
).pack(side="left")


# ---------- Bill table ----------
table_header = tk.Frame(main, bg=BG)
table_header.grid(row=1, column=0, sticky="ew", pady=(14, 7))

tk.Label(
    table_header,
    text="Bill items",
    font=("Arial", 14, "bold"),
    bg=BG,
    fg=NAVY
).pack(side="left")

tk.Button(
    table_header,
    text="Remove selected",
    command=remove_selected,
    font=("Arial", 9, "bold"),
    bg="#E8EDF5",
    fg=TEXT,
    relief="flat",
    padx=12,
    pady=6,
    cursor="hand2"
).pack(side="right")

table_card = tk.Frame(
    main,
    bg=CARD,
    highlightbackground=BORDER,
    highlightthickness=1
)
table_card.grid(row=2, column=0, sticky="nsew")
main.grid_rowconfigure(2, weight=1)

columns = ("item", "quantity", "price", "total")
table = ttk.Treeview(
    table_card,
    columns=columns,
    show="headings",
    style="Billing.Treeview",
    selectmode="extended"
)
table.heading("item", text="ITEM")
table.heading("quantity", text="QUANTITY")
table.heading("price", text="PRICE")
table.heading("total", text="TOTAL")

table.column("item", width=350, anchor="w")
table.column("quantity", width=130, anchor="center")
table.column("price", width=150, anchor="e")
table.column("total", width=150, anchor="e")

scrollbar = ttk.Scrollbar(table_card, orient="vertical", command=table.yview)
table.configure(yscrollcommand=scrollbar.set)
table.pack(side="left", fill="both", expand=True, padx=(6, 0), pady=6)
scrollbar.pack(side="right", fill="y", padx=(0, 6), pady=6)


# ---------- Fixed footer: status and grand total ----------
footer = tk.Frame(window, bg=NAVY, height=68)
footer.grid(row=2, column=0, sticky="ew")
footer.grid_propagate(False)
footer.grid_columnconfigure(0, weight=1)

status_text = tk.StringVar()
tk.Label(
    footer,
    textvariable=status_text,
    font=("Arial", 10),
    bg=NAVY,
    fg="#C5D3EA"
).grid(row=0, column=0, sticky="w", padx=24)

tk.Label(
    footer,
    text="GRAND TOTAL",
    font=("Arial", 10, "bold"),
    bg=NAVY,
    fg="#C5D3EA"
).grid(row=0, column=1, padx=(10, 12))

grand_total_label = tk.Label(
    footer,
    text="₹0.00",
    font=("Arial", 18, "bold"),
    bg=NAVY,
    fg="white"
)
grand_total_label.grid(row=0, column=2, sticky="e", padx=(0, 24))

item_text.focus_set()
window.mainloop()