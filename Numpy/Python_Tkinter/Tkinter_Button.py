import tkinter as tk

window = tk.Tk()
window.geometry("200x300")

def say_hello():
    label.config(text="Hello!")

button = tk.Button(window, text="Click me", command=say_hello)
button.pack()

label = tk.Label(window)
label.pack()

window.mainloop()

import tkinter as tk

window = tk.Tk()

window.geometry("300x200")

count = 0

def add_one():
    global count
    count = count + 1
    label.config(text = count)

label = tk.Label(window, text=count, font=("Arial", 24))
label.pack()

button = tk.Button(window, text="Add 1", command=add_one, fg="white", bg="black", padx=200)
button.pack()

window.mainloop()

import tkinter as tk

window = tk.Tk()

window.geometry("300x200")

button = tk.Button(window, text = "Quit", command=window.destroy)

button.pack()

window.mainloop()
