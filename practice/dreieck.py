import tkinter as tk

root = tk.Tk()

root.title("Dreieck")

root.geometry("600x600")

entry = tk.Entry(root)
entry.pack()

label = tk.Label(root, text="")
label.pack()

def calc():
      längeA = float(entry.get())
      längeB = float(entry.get())

      berechnungFlächeInhalt = längeA * längeB / 2

      label.config(text = f"Die Fläche des Rechtecks beträgt: {berechnungFlächeInhalt:.2f} cm²")


button = tk.Button(root, text = "Calculate", command = calc)
button.pack()
root.mainloop()