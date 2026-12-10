"""
zahl = 0

while zahl < 10:
      zahl += 1
      print(zahl)
"""

"""
n = int(input("Gib eine zahl ein: "))
summe = 0
count = 1

while n >= count:
  
      summe = summe + count   
      count = count + 1
      
print(summe)
print("ende")
"""

"""
eingabePass = ""
passwort = "budu"

while eingabePass != passwort:
      eingabePass = input("Bitte Passwort eingeben: ")
      if eingabePass != passwort:
            print("Falsch!")
      else:
            print("Richtig! Zugriff erlaubt")
"""

zahl = 2
while zahl % 2 == 0 and zahl <= 20:
      print(zahl)
      zahl += 2

"""
geheimZahl = 5
rat = 0
while geheimZahl != rat:
      rat = int(input("Rate die Zahl: "))
      if rat > geheimZahl:
            print("Zu hoch")
      else:
            print("Zu niedrig")

print("Richtig! Du hast gewonnen")
"""