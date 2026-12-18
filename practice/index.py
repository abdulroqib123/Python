import tkinter as tk

root = tk.Tk()

root.title("Test")

root.geometry("600x600")

label = tk.Label(root, text="")

i = 0
def count():
      global i
      i += 1
      label.config(text = f"Click count: {i}")


label.pack()
button = tk.Button(root, text = "click to count", command = count)
button.pack(pady=20)
root.mainloop()