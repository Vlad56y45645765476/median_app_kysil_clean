import tkinter as tk
from tkinter import filedialog, messagebox
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import statistics
import re

def parse_numbers(text):
    parts = re.split(r"[,\s]+", text.strip())
    nums = []
    for p in parts:
        if p == "":
            continue
        p = p.replace(",", ".")
        try:
            nums.append(float(p))
        except:
            pass
    return nums

def process():
    text = input_field.get("1.0", "end").strip()
    nums = parse_numbers(text)
    if not nums:
        messagebox.showerror("Chyba", "Zadajte platné čísla.")
        return
    try:
        d = int(d_entry.get())
    except:
        messagebox.showerror("Chyba", "D musí byť celé číslo.")
        return
    rounded = [round(x, d) for x in nums]
    try:
        med = statistics.median(rounded)
    except Exception as e:
        messagebox.showerror("Chyba mediánu", str(e))
        return
    rounded_field.config(state="normal")
    rounded_field.delete("1.0", "end")
    for x in rounded:
        rounded_field.insert("end", f"{x}\n")
    rounded_field.config(state="disabled")
    median_label.config(text=f"Medián: {med}")
    plt.close("all")
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.hist(rounded, bins=min(20, max(1, len(rounded))), alpha=0.7, color="#4a90e2")
    ax.axvline(med, color="red", linestyle="--", linewidth=1)
    ax.set_title(f"Histogram (D={d})", fontsize=10)
    ax.set_xlabel("Hodnota", fontsize=9)
    ax.set_ylabel("Frekvencia", fontsize=9)
    fig.tight_layout()
    global fig_canvas, fig_object
    fig_object = fig
    for widget in canvas_frame.winfo_children():
        widget.destroy()
    fig_canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
    fig_canvas.get_tk_widget().pack(fill="both", expand=True)
    fig_canvas.draw()

def save_graph():
    global fig_object
    if fig_object is None:
        messagebox.showerror("Chyba", "Najprv vytvorte graf.")
        return
    filename = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG", "*.png")])
    if filename:
        fig_object.savefig(filename)
        messagebox.showinfo("Uložené", f"Graf bol uložený do:\n{filename}")

root = tk.Tk()
root.title("Median App (Mini Design)")
root.geometry("750x600")
root.configure(bg="#f0f4f8")

tk.Label(root, text="Výpočet mediánu", font=("Arial", 18, "bold"),
         bg="#f0f4f8", fg="#004080").pack(pady=8)

tk.Label(root, text="Zadajte M desatinných čísel:", bg="#f0f4f8", fg="#004080").pack(anchor="w", padx=10)
input_field = tk.Text(root, height=5)
input_field.pack(fill="x", padx=10)

frame_d = tk.Frame(root, bg="#f0f4f8")
frame_d.pack(anchor="w", padx=10, pady=5)
tk.Label(frame_d, text="Zaokrúhliť na D miest:", bg="#f0f4f8", fg="#004080").pack(side="left")
d_entry = tk.Entry(frame_d, width=5)
d_entry.insert(0, "2")
d_entry.pack(side="left")

btn_frame = tk.Frame(root, bg="#f0f4f8")
btn_frame.pack(anchor="w", padx=10, pady=5)
tk.Button(btn_frame, text="Spracovať", bg="#4a90e2", fg="white", width=12, command=process).pack(side="left", padx=5)
tk.Button(btn_frame, text="Uložiť graf", bg="#50e3c2", fg="white", width=12, command=save_graph).pack(side="left", padx=5)

tk.Label(root, text="Zaokrúhlené hodnoty:", bg="#f0f4f8", fg="#004080").pack(anchor="w", padx=10)
rounded_field = tk.Text(root, height=5, state="disabled")
rounded_field.pack(fill="x", padx=10)

median_label = tk.Label(root, text="Medián: ", bg="#f0f4f8", fg="#004080", font=("Arial", 12, "bold"))
median_label.pack(anchor="w", padx=10, pady=5)

canvas_frame = tk.Frame(root, height=250, bg="#f0f4f8")
canvas_frame.pack(fill="both", expand=True, padx=10, pady=10)

fig_canvas = None
fig_object = None

root.mainloop()
