import tkinter as tk

# Data
production = 1250
target = 1500
downtime = 45

# Window
root = tk.Tk()
root.title("Production Dashboard")
root.geometry("400x400")
root.config(bg="white")

# Title
tk.Label(root, text="Production Dashboard", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

# Cards
label1 = tk.Label(root, text=f"Today Production: {production}", font=("Arial", 14), bg="white")
label1.pack(pady=10)

label2 = tk.Label(root, text=f"Target: {target}", font=("Arial", 14), bg="white")
label2.pack(pady=10)

label3 = tk.Label(root, text=f"Downtime: {downtime} Min", font=("Arial", 14), bg="white")
label3.pack(pady=10)

# Button Function
def add():
    global production
    production = production + 10
    label1.config(text=f"Today Production: {production}")

# Button
tk.Button(root, text="Add Production", font=("Arial", 12), bg="green", fg="white", command=add).pack(pady=20)
tk.Label(root, text="By Mamatha", bg="white").pack(pady=10)

root.mainloop()
