import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- Validation ----------------
def validate_numeric(value):
    if value == "":
        return True
    try:
        float(value)
        return True
    except ValueError:
        return False

# ---------------- Calculations ----------------
def calculate_inner_capacity():
    try:
        ID = float(entry_inner_id.get())
        if ID <= 0:
            raise ValueError

        if unit_var.get() == "BBL/ft":
            capacity = (ID ** 2) / 1029.4
            unit_text = "BBL/ft"
        else:
            capacity = (ID ** 2) / 1273240
            unit_text = "m³/m"

        inner_result_var.set(f"{capacity:.6f} {unit_text}")
    except ValueError:
        messagebox.showerror("Input Error", "Enter a valid positive number")

def calculate_annular_capacity():
    try:
        OD = float(entry_od.get())
        ID = float(entry_id.get())
        if OD <= 0 or ID <= 0 or OD <= ID:
            raise ValueError

        if unit_var.get() == "BBL/ft":
            capacity = (OD ** 2 - ID ** 2) / 1029.4
            unit_text = "BBL/ft"
        else:
            capacity = (OD ** 2 - ID ** 2) / 1273240
            unit_text = "m³/m"

        annular_result_var.set(f"{capacity:.6f} {unit_text}")
    except ValueError:
        messagebox.showerror("Input Error", "Ensure OD > ID and both are positive")

# ---------------- UI Logic ----------------
def selection_changed(event=None):
    if calc_type.get() == "Inner Capacity":
        annular_frame.pack_forget()
        inner_frame.pack(fill="x", padx=15, pady=10)
    else:
        inner_frame.pack_forget()
        annular_frame.pack(fill="x", padx=15, pady=10)

def unit_changed(event=None):
    unit = unit_var.get()
    unit_label = "inches" if unit == "BBL/ft" else "mm"

    inner_label.config(text=f"Inner Diameter ({unit_label})")
    od_label.config(text=f"Outer Diameter ({unit_label})")
    id_label.config(text=f"Inner Diameter ({unit_label})")

    reset_all()  # lock wrong-unit input by clearing fields

def reset_all():
    entry_inner_id.delete(0, tk.END)
    entry_od.delete(0, tk.END)
    entry_id.delete(0, tk.END)
    inner_result_var.set("")
    annular_result_var.set("")

# ---------------- Main Window ----------------
root = tk.Tk()
root.title("Capacity Calculator")
root.geometry("560x500")
root.resizable(False, False)

vcmd = (root.register(validate_numeric), "%P")

# ---------------- Selectors ----------------
calc_type = tk.StringVar(value="Inner Capacity")
unit_var = tk.StringVar(value="BBL/ft")

ttk.Combobox(
    root, textvariable=calc_type,
    values=["Inner Capacity", "Annular Cap / Metal Dis"],
    state="readonly", width=30
).pack(pady=(15, 5))

ttk.Combobox(
    root, textvariable=unit_var,
    values=["BBL/ft", "m³/m"],
    state="readonly", width=15
).pack(pady=(0, 15))

# ---------------- Inner Capacity Frame ----------------
inner_frame = ttk.LabelFrame(root, text="Inner Capacity Calculator")

inner_label = ttk.Label(inner_frame, text="Inner Diameter (inches)")
inner_label.pack(anchor="w", padx=10, pady=(10, 3))

entry_inner_id = ttk.Entry(inner_frame, validate="key", validatecommand=vcmd)
entry_inner_id.pack(fill="x", padx=10)

ttk.Button(inner_frame, text="Calculate", command=calculate_inner_capacity).pack(pady=10)

inner_result_var = tk.StringVar()
ttk.Label(inner_frame, textvariable=inner_result_var).pack(pady=(0, 10))

inner_frame.pack(fill="x", padx=15, pady=10)

# ---------------- Annular Capacity Frame ----------------
annular_frame = ttk.LabelFrame(root, text="Annular Cap / Metal Dis")

od_label = ttk.Label(annular_frame, text="Outer Diameter (inches)")
od_label.pack(anchor="w", padx=10, pady=(10, 3))

entry_od = ttk.Entry(annular_frame, validate="key", validatecommand=vcmd)
entry_od.pack(fill="x", padx=10)

id_label = ttk.Label(annular_frame, text="Inner Diameter (inches)")
id_label.pack(anchor="w", padx=10, pady=(10, 3))

entry_id = ttk.Entry(annular_frame, validate="key", validatecommand=vcmd)
entry_id.pack(fill="x", padx=10)

ttk.Button(annular_frame, text="Calculate", command=calculate_annular_capacity).pack(pady=10)

annular_result_var = tk.StringVar()
ttk.Label(annular_frame, textvariable=annular_result_var).pack(pady=(0, 10))

# ---------------- Reset Button ----------------
ttk.Button(root, text="Reset All", command=reset_all).pack(pady=10)

# ---------------- Bindings ----------------
root.bind_all("<<ComboboxSelected>>", selection_changed)
unit_var.trace_add("write", lambda *args: unit_changed())

root.mainloop()
