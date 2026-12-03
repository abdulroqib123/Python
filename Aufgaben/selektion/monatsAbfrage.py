monat = int(input("Gib die Zahl ein Monat ein (1 -12): "))

monatName = ""

match monat:
      case 1:
            monatName = "Januar"
      case 2:
            monatName = "Februar"
      case 3:
            monatName = "März"
      case 4:
            monatName = "April"
      case 5:
            monatName = "Mai"
      case 6:
            monatName = "Juni"
      case 7:
            monatName = "Juli"
      case 8:
            monatName = "August"
      case 9:
            monatName = "September"
      case 10:
            monatName = "Oktober"
      case 11:
            monatName = "November"
      case 12:
            monatName = "Dezember"
      case _:
            monatName = "Falche Monatsnumer"

print(monatName)