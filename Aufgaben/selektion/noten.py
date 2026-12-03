note = int(input("Gib deine Note ein (1 bis 6): "))

wort = ""

match note:
      case 1:
            wort = "Sehr gut"
      case 2:
            wort = "Gut"
      case 3:
            wort = "Befriedigend"
      case 4:
            wort = "Ausreichend"
      case 5:
            wort = "Mangelhaft"
      case 6:
            wort = "Unbefriedeigend"
      case _:
            wort = "Falsche Eingabe"

print(wort)