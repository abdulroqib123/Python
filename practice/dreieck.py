import tkinter as tk

root = tk.Tk()

root.title("Dreieck")

root.geometry("600x600")

entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

label = tk.Label(root, text="")
label.pack()

def calc():
      längeA = float(entry1.get())
      längeB = float(entry2.get())

      berechnungFlächeInhalt = längeA * längeB / 2

      entry1.delete(0, tk.END)
      entry2.delete(0, tk.END)

      label.config(text = f"Die Fläche des Rechtecks beträgt: {berechnungFlächeInhalt:.2f} cm²")


button = tk.Button(root, text = "Calculate", command = calc)
button.pack()
root.mainloop()