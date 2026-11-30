for i in range(1, 6):
   print(f"{i * 3}")


tall = int(input("Skriv inn heltall "))
for i in range(1, 11):
    print(f"{i} * {tall} = {i * tall}")

poeng = [12, 18, 24, 30]
total = 0
for verdi in poeng:
    total += verdi
print(total)
print(f"gjennomsnitt av poeng er {total/len(poeng)}" )

varer = ["melk", "brød", "ost", "egg"]
vare = input("Skriv inn en vare ")
if vare in varer:
    varer.remove(vare)
    print(varer)
else:
    print("Varen finnes ikke")

boker = ["Python", "Java", "HTML", "CSS"]
boker.remove("Java")
boker.append("SQL")
boker[0] = "JavaScript"
print(boker)
print(len(boker))

print("-" * 40)

tall = [3, 8, 12, 5, 20, 7]
for verdi in tall:
    if verdi > 7:
        print(verdi)

print("-" * 40)

priser = [25, 80, 40, 120, 15]
total = 0
for pris in priser:
    if pris > 50:
        total += pris
print(total)
print("-" * 40)
tall = int(input("Skriv inn et heltall "))
for i in range(1, 6):
    print(f"{i} * {tall} = {i * tall}")

print("-" * 40)

navn = ["Anna", "Erik", "Maria", "Ola"]
brukerens_navn = input("Skriv inn et navn ")
if brukerens_navn in navn:
    navn.remove(brukerens_navn)
    print(navn)
else:
    print("Navnet finnes ikke")