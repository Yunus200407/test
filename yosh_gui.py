import tkinter as tk
from tkinter import simpledialog, messagebox

# GUI oynasini yaratish
root = tk.Tk()
root.withdraw()  # Asosiy oynani yashirish

# Foydalanuvchidan yoshini so'rash
yosh = simpledialog.askinteger("Yosh tekshiruvchi", "Yoshingizni kiriting:")

# Balog‘at yoshini tekshirish
if yosh is not None:  # foydalanuvchi bekor qilmagan bo‘lsa
    if yosh >= 18:
        messagebox.showinfo("Natija", "Balog‘at yoshida")
    else:
        messagebox.showinfo("Natija", "Balog‘at yoshida emas")
else : messagebox.showinfo("Natija ", "Test")
if yosh == 1:
    messagebox.showinfo("Test")