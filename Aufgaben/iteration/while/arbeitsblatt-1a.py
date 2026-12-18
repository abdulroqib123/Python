"""
wortEingabe = ""
wortCount = 0

while wortEingabe != "stop":
      wortCount += 1
      wortEingabe = input("Gib ein wort ein: ").lower()

print(f"Du hast {wortCount} Wörter eingegeben")
"""

"""
message = ""

while message != "tschüss":
      message = input("Nachricht: ").lower()
      if message == "hallo":
            print("Hi!")
      elif message == "wie geht's?":
            print("Gut, danke!")

print("Tschüss")
"""

"""
liste = []
artikel = ""

while artikel != "fertig":
      artikel = input("Gib ein Artikel ein: ")
      liste.append(artikel)

i = 0
while i < len(liste):
      print(f"Artikel: {liste[i]}")
      i += 1
"""


"""
passwort = "gigstar423"
passEingabe = ""
versuch = 0

while passEingabe != passwort and versuch < 3:
      passEingabe = input("Gib deine Passwort ein: ")
      versuch += 1

      if versuch == 3:
            print("Zugriff gespärrt")

      elif passEingabe == passwort:
            print("Zugriff erlaubt")
"""

"""
nameEingabe = ""

while len(nameEingabe) <= 3:
      nameEingabe = input("Gib eine Name ein: ")

print(f"Hallo, {nameEingabe}!")
"""