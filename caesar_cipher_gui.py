import tkinter as tk
from tkinter import filedialog, messagebox

# ---------------- Cipher Logic ----------------
ALPHABET_SIZE = 26
is_dark_mode = False

def caesar_cipher(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % ALPHABET_SIZE + base))
        else:
            result.append(char)
    return "".join(result)

# ---------------- Core Actions ----------------
def process(mode):
    try:
        text = entry_text.get()
        shift = int(entry_shift.get())
        if not text:
            messagebox.showwarning("Input Error", "Message cannot be empty")
            return
        if mode == "decrypt":
            shift = -shift
        output = caesar_cipher(text, shift)
        show_result(output)
    except ValueError:
        messagebox.showerror("Error", "Shift value must be a number")

def show_result(text):
    result_box.config(state="normal")
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, text)
    result_box.config(state="disabled")

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(result_box.get("1.0", tk.END))
    messagebox.showinfo("Copied", "Result copied to clipboard!")

def toggle_theme():
    global is_dark_mode
    is_dark_mode = not is_dark_mode
    if is_dark_mode:
        root.configure(bg="#1e1e1e")
        card.configure(bg="#2c2c2c")
        fg = "white"
        result_box.configure(bg="#333", fg="white")
        toggle_btn.config(text="🌗 Toggle Light Mode")
    else:
        root.configure(bg="#f4f6f7")
        card.configure(bg="white")
        fg = "black"
        result_box.configure(bg="#f8f9f9", fg="black")
        toggle_btn.config(text="🌗 Toggle Dark Mode")
    for widget in card.winfo_children():
        try:
            widget.configure(bg=card["bg"], fg=fg)
        except:
            pass

# ---------------- GUI ----------------
root = tk.Tk()
root.title("🔐 Caesar Cipher Tool")
root.geometry("600x600")
root.configure(bg="#f4f6f7")
root.resizable(True, True)

# ---------------- Card Frame ----------------
card = tk.Frame(root, bg="white", bd=2, relief="ridge")
card.place(relx=0.5, rely=0.55, anchor="center", width=560, height=560)

# Toggle Theme Button on top
toggle_btn = tk.Button(root, text="🌗 Toggle Dark Mode", command=toggle_theme, bg="#f39c12", fg="white", font=("Segoe UI", 10, "bold"))
toggle_btn.place(relx=0.5, rely=0.02, anchor="n", width=140, height=30)

# Header
tk.Label(card, text="🔐 Caesar Cipher Tool", font=("Segoe UI", 20, "bold"), bg="white").pack(pady=10)
tk.Label(card, text="Cybersecurity Educational Tool", font=("Segoe UI", 10), bg="white", fg="#666").pack()

# Message Entry
tk.Label(card, text="Message", bg="white", anchor="w").pack(fill="x", padx=30, pady=(15, 0))
entry_text = tk.Entry(card, width=50, font=("Segoe UI", 11))
entry_text.pack(padx=30, pady=5)

# Shift Entry
tk.Label(card, text="Shift Value", bg="white", anchor="w").pack(fill="x", padx=30)
entry_shift = tk.Entry(card, width=50)  # aligned to edge like message box
entry_shift.pack(padx=30, pady=5)

# ---------------- Buttons ----------------
btn_frame = tk.Frame(card, bg="white")
btn_frame.pack(pady=15)

def make_hover(btn, color):
    btn.bind("<Enter>", lambda e: btn.config(bg=color))
    btn.bind("<Leave>", lambda e: btn.config(bg=btn.default_bg))

btn_encrypt = tk.Button(btn_frame, text="Encrypt", width=12, bg="#27ae60", fg="white", command=lambda: process("encrypt"))
btn_encrypt.grid(row=0, column=0, padx=5)
btn_encrypt.default_bg = "#27ae60"
make_hover(btn_encrypt, "#2ecc71")

btn_decrypt = tk.Button(btn_frame, text="Decrypt", width=12, bg="#2980b9", fg="white", command=lambda: process("decrypt"))
btn_decrypt.grid(row=0, column=1, padx=5)
btn_decrypt.default_bg = "#2980b9"
make_hover(btn_decrypt, "#3498db")

btn_brute = tk.Button(btn_frame, text="Brute Force 🔓", width=14, bg="#c0392b", fg="white", command=lambda: process("decrypt"))  # placeholder
btn_brute.grid(row=0, column=2, padx=5)
btn_brute.default_bg = "#c0392b"
make_hover(btn_brute, "#e74c3c")

# Result Box
tk.Label(card, text="Result", bg="white", anchor="w").pack(fill="x", padx=30)
result_box = tk.Text(card, height=10, width=60, state="disabled", bg="#f8f9f9")
result_box.pack(padx=30, pady=5)

# Extra Buttons
extra_frame = tk.Frame(card, bg="white")
extra_frame.pack(pady=10)
tk.Button(extra_frame, text="📋 Copy Result", command=copy_to_clipboard).grid(row=0, column=0, padx=10)

# Footer
tk.Label(card, text="Educational Security Tool • Caesar Cipher", bg="white", fg="#888").pack(side="bottom", pady=10)

root.mainloop()
