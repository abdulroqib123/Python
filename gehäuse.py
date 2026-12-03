esRegnet = input("Regenet es ( ja oder nein): ").lower()
bodenFeucht = int(input("Gib den Bodenfeucht ein (In %): "))

pumpeAn = False

if bodenFeucht < 30 and esRegnet == "nein":
      pumpeAn = True
else:
      pumpeAn = False

print(pumpeAn)


temp = int(input("GIb die Temparature ein: "))
lufterAn = False

if temp > 30:
      lufterAn = True
else:
      lufterAN = False

print(lufterAn)