import tkinter as tk

root = tk.Tk()

root.title("Test")

root.geometry("600x600")


def count():
      i = 0
      i += 1
      print(f"Click count: {i}")


button = tk.Button(root, text = "click to count", command = count)
button.pack(pady=20)
root.mainloop()