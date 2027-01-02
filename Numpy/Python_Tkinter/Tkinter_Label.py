import tkinter as tk

window = tk.Tk()

window.geometry("300x200")

label1 = tk.Label(window, text="Hello world", font=("Arial", 24), fg="white", bg="green", padx=20, pady=45)
label1.pack()

label2 = tk.Label(window, text="Hello anotherworld", font=("Arial", 24), fg="white", bg="black", padx=20, pady=45)
label2.pack()

window.mainloop()