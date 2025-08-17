import tkinter as tk
from tkinter import ttk, messagebox

# ---------- Conversion helpers ----------
def c_to_f(c): return (c * 9/5) + 32
def c_to_k(c): return c + 273.15
def f_to_c(f): return (f - 32) * 5/9
def f_to_k(f): return (f - 32) * 5/9 + 273.15
def k_to_c(k): return k - 273.15
def k_to_f(k): return (k - 273.15) * 9/5 + 32

def format_num(x, places):
    try:
        p = int(places)
    except:
        p = 2
    return f"{x:.{p}f}"

# ---------- GUI actions ----------
def convert():
    scale = scale_var.get()
    raw = entry_var.get().strip()
    places = decimals_var.get()

    if not raw:
        messagebox.showerror("Input required", "Please enter a temperature value.")
        return

    try:
        val = float(raw)
    except ValueError:
        messagebox.showerror("Invalid value", "Please enter a valid number (e.g., 36.6).")
        return

    try:
        if scale == "C (Celsius)":
            c = val
            f = c_to_f(c)
            k = c_to_k(c)
            if k < 0:
                messagebox.showwarning("Physical limit",
                    "Resulting Kelvin is negative (below absolute zero). Check your input.")
        elif scale == "F (Fahrenheit)":
            f = val
            c = f_to_c(f)
            k = f_to_k(f)
            if k < 0:
                messagebox.showwarning("Physical limit",
                    "Resulting Kelvin is negative (below absolute zero). Check your input.")
        elif scale == "K (Kelvin)":
            k = val
            if k < 0:
                messagebox.showerror("Invalid Kelvin", "Kelvin cannot be negative.")
                return
            c = k_to_c(k)
            f = k_to_f(k)
        else:
            messagebox.showerror("Missing scale", "Please choose the input scale.")
            return

        # Display nicely formatted values
        c_out_var.set(f"{format_num(c, places)} °C")
        f_out_var.set(f"{format_num(f, places)} °F")
        k_out_var.set(f"{format_num(k, places)} K")

    except Exception as e:
        messagebox.showerror("Conversion error", f"Something went wrong:\n{e}")

def clear():
    entry_var.set("")
    c_out_var.set("—")
    f_out_var.set("—")
    k_out_var.set("—")
    entry.focus_set()

def swap_scale(target_scale_label):
    # Take current displayed value of the chosen scale (if valid), move it to input
    mapping = {
        "C": (c_out_var, "C (Celsius)"),
        "F": (f_out_var, "F (Fahrenheit)"),
        "K": (k_out_var, "K (Kelvin)"),
    }
    var, label = mapping[target_scale_label]
    text = var.get()
    # Strip unit if present
    for suf in ["°C", "°F", "K"]:
        text = text.replace(suf, "").strip()
    text = text.replace("—", "").strip()
    if not text:
        return
    try:
        value = float(text)
    except ValueError:
        return
    entry_var.set(str(value))
    scale_var.set(label)

# ---------- Build GUI ----------
root = tk.Tk()
root.title("Temperature Converter (C / F / K)")

# Main frame
frm = ttk.Frame(root, padding=14)
frm.grid(sticky="nsew")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# Input row
ttk.Label(frm, text="Input value:").grid(row=0, column=0, sticky="w", padx=(0,8))
entry_var = tk.StringVar()
entry = ttk.Entry(frm, textvariable=entry_var, width=18)
entry.grid(row=0, column=1, sticky="w")

ttk.Label(frm, text="Input scale:").grid(row=0, column=2, sticky="e", padx=(14,8))
scale_var = tk.StringVar(value="C (Celsius)")
scale_cb = ttk.Combobox(frm, textvariable=scale_var, width=16, state="readonly",
                        values=["C (Celsius)", "F (Fahrenheit)", "K (Kelvin)"])
scale_cb.grid(row=0, column=3, sticky="w")

ttk.Label(frm, text="Decimals:").grid(row=0, column=4, sticky="e", padx=(14,8))
decimals_var = tk.StringVar(value="2")
decimals_cb = ttk.Combobox(frm, textvariable=decimals_var, width=4, state="readonly",
                           values=[str(i) for i in range(0, 6)])
decimals_cb.grid(row=0, column=5, sticky="w")

# Buttons
btn_frame = ttk.Frame(frm)
btn_frame.grid(row=1, column=0, columnspan=6, sticky="ew", pady=(10,6))
for i in range(4):
    btn_frame.columnconfigure(i, weight=1)

convert_btn = ttk.Button(btn_frame, text="Convert", command=convert)
convert_btn.grid(row=0, column=0, sticky="ew")
clear_btn = ttk.Button(btn_frame, text="Clear", command=clear)
clear_btn.grid(row=0, column=1, sticky="ew")
quit_btn = ttk.Button(btn_frame, text="Quit", command=root.destroy)
quit_btn.grid(row=0, column=2, sticky="ew")

# Output section
sep = ttk.Separator(frm)
sep.grid(row=2, column=0, columnspan=6, sticky="ew", pady=(8,8))

ttk.Label(frm, text="Results").grid(row=3, column=0, sticky="w")

c_out_var = tk.StringVar(value="—")
f_out_var = tk.StringVar(value="—")
k_out_var = tk.StringVar(value="—")

row_base = 4
# Celsius
ttk.Label(frm, text="Celsius (°C):").grid(row=row_base, column=0, sticky="w")
ttk.Label(frm, textvariable=c_out_var).grid(row=row_base, column=1, sticky="w")
swap_c = ttk.Button(frm, text="Use as input", command=lambda: swap_scale("C"))
swap_c.grid(row=row_base, column=2, sticky="w", padx=(8,0))

# Fahrenheit
ttk.Label(frm, text="Fahrenheit (°F):").grid(row=row_base+1, column=0, sticky="w")
ttk.Label(frm, textvariable=f_out_var).grid(row=row_base+1, column=1, sticky="w")
swap_f = ttk.Button(frm, text="Use as input", command=lambda: swap_scale("F"))
swap_f.grid(row=row_base+1, column=2, sticky="w", padx=(8,0))

# Kelvin
ttk.Label(frm, text="Kelvin (K):").grid(row=row_base+2, column=0, sticky="w")
ttk.Label(frm, textvariable=k_out_var).grid(row=row_base+2, column=1, sticky="w")
swap_k = ttk.Button(frm, text="Use as input", command=lambda: swap_scale("K"))
swap_k.grid(row=row_base+2, column=2, sticky="w", padx=(8,0))

# Nice resizing
for c in range(6):
    frm.columnconfigure(c, weight=1)

entry.focus_set()
root.mainloop()