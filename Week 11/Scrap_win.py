from Scrapper import get_car_data, save_to_csv
from tkinter import ttk, messagebox, filedialog
import tkinter as tk
import threading

BG     = "#0f1117"
CARD   = "#1a1d27"
ACCENT = "#e8ff00"
TEAL   = "#00d4aa"
TEXT   = "#f0f0f0"
MUTED  = "#6b7280"

def display_data(car):
    btn_find.config(state="disabled", text="Loading...")
    btn_save.config(state="disabled")
    text_area.delete(1.0, tk.END)

    def fetch():
        data = get_car_data(car)
        root.after(0, update_ui, data)

    threading.Thread(target=fetch, daemon=True).start()

def update_ui(data):
    global current_data
    current_data = data
    text_area.delete(1.0, tk.END)

    if not data:
        text_area.insert(tk.END, "  Koi data nahi mila. Manufacturer naam check karo.\n")
        btn_find.config(state="normal", text="Find Price")
        return

    text_area.insert(tk.END, f"  {'CAR MODEL':<45} {'PRICE':>20}\n", "header")
    text_area.insert(tk.END, "  " + "─" * 65 + "\n", "divider")

    for i, item in enumerate(data):
        tag = "even" if i % 2 == 0 else "odd"
        text_area.insert(tk.END,
            f"  {item['name']:<45} {item['price']:>20}\n", tag)

    text_area.insert(tk.END, "  " + "─" * 65 + "\n", "divider")
    text_area.insert(tk.END, f"  Total: {len(data)} models\n", "footer")

    btn_find.config(state="normal", text="Find Price")
    btn_save.config(state="normal")

def save_data():
    if not current_data:
        return
    path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")],
        initialfile=f"{dropdown.get()}_prices.csv"
    )
    if not path:
        return
    saved = save_to_csv(current_data, path)
    if saved:
        messagebox.showinfo("Saved!", f"CSV save ho gayi:\n{saved}")


current_data = []
root = tk.Tk()
root.title("PakWheels Car Price Scraper")
root.geometry("680x500")
root.configure(bg=BG)
root.resizable(True, True)


header = tk.Frame(root, bg=CARD, pady=12)
header.pack(fill="x")
tk.Label(header, text="⚡ PAKWHEELS SCRAPER",
         font=("Courier New", 18, "bold"), bg=CARD, fg=ACCENT).pack(side="left", padx=20)


ctrl = tk.Frame(root, bg=BG, pady=14, padx=20)
ctrl.pack(fill="x")

tk.Label(ctrl, text="Manufacturer:", font=("Courier New", 11, "bold"),
         bg=BG, fg=TEXT).pack(side="left")

cars = ['kia', 'honda', 'toyota', 'suzuki', 'hyundai']
dropdown = ttk.Combobox(root, values=cars, font=("Courier New", 11), width=14)
dropdown.current(3)
dropdown.pack(in_=ctrl, side="left", padx=(8, 12), ipady=4)


style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox", fieldbackground=CARD, background=CARD,
                foreground=ACCENT, selectbackground=TEAL)

btn_find = tk.Button(ctrl, text="Find Price",
                     font=("Courier New", 10, "bold"),
                     bg=ACCENT, fg=BG, relief="flat", cursor="hand2",
                     activebackground=TEAL, activeforeground=BG,
                     command=lambda: display_data(dropdown.get()),
                     padx=12, pady=4)
btn_find.pack(side="left")

btn_save = tk.Button(ctrl, text="Save CSV ↓",
                     font=("Courier New", 10, "bold"),
                     bg=CARD, fg=TEAL, relief="flat", cursor="hand2",
                     activebackground=TEAL, activeforeground=BG,
                     command=save_data, padx=12, pady=4, state="disabled")
btn_save.pack(side="left", padx=(10, 0))

txt_frame = tk.Frame(root, bg=BG, padx=20, pady=4)
txt_frame.pack(fill="both", expand=True)

text_area = tk.Text(txt_frame, height=15, width=70,
                    bg=CARD, fg=TEXT, font=("Courier New", 10),
                    relief="flat", bd=0, padx=6, pady=6,
                    insertbackground=ACCENT, selectbackground=TEAL)
text_area.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(txt_frame, command=text_area.yview, bg=CARD)
scrollbar.pack(side="right", fill="y")
text_area.config(yscrollcommand=scrollbar.set)


text_area.tag_config("header",  foreground=ACCENT, font=("Courier New", 10, "bold"))
text_area.tag_config("divider", foreground=MUTED)
text_area.tag_config("even",    foreground=TEXT)
text_area.tag_config("odd",     foreground="#c8c8c8")
text_area.tag_config("footer",  foreground=TEAL, font=("Courier New", 10, "bold"))


tk.Label(root, text="Manufacturer select karo aur Find Price dabao",
         font=("Courier New", 9), bg=CARD, fg=MUTED, pady=7).pack(fill="x", side="bottom")

root.mainloop()