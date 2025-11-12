import qrcode
import tkinter as tk
from tkinter import messagebox, filedialog

def generate_qr():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Warning", "Please enter a URL first!")
        return

    # Choose where to save file
    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png")],
        title="Save QR Code As"
    )

    if not file_path:
        return  # user cancelled

    qr = qrcode.QRCode()
    qr.add_data(url)
    img = qr.make_image()
    img.save(file_path)

    messagebox.showinfo("Success", f"QR Code saved to:\n{file_path}")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("QR Code Generator")
root.geometry("400x200")

# Label
tk.Label(root, text="Enter URL :", font=("Arial", 14)).pack(pady=10)

# Input field
url_entry = tk.Entry(root, width=40, font=("Arial", 10))
url_entry.pack(pady=5)

# Generate button
generate_btn = tk.Button(root, text="Generate QR Code", font=("Arial", 11, "bold"),
                         bg="#4CAF50", fg="white", command=generate_qr)
generate_btn.pack(pady=15)

root.mainloop()
