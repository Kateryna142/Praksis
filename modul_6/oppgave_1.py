fruktskal = ["eple", "banan", "pære", "kiwi"]

print(fruktskal[0]) # eple
print(fruktskal)
print(type(fruktskal))

# Jeg tror jeg får banan.
print(fruktskal[1])

# Jeg tror jeg får kiwi.
print(fruktskal[3])
print(len(fruktskal))
# print(fruktskal[4]) # fruktskal[4] gir IndexError fordi den siste gyldige indeksen er 3.
fruktskal.append("mango")
fruktskal.remove("banan")

print(fruktskal)
print(len(fruktskal))

# append() legger til et element på slutten av lista.
# remove() fjerner et element fra lista.
# Kiwi har nå indeks 2 fordi banan er fjernet.

valgt_frukt = input("Hvilken frukt vil du ha? ")

if valgt_frukt in fruktskal:
    print(f"Værsågod, her er en {valgt_frukt}!")
    fruktskal.remove(valgt_frukt)
else:
    print(f"Beklager, vi har ikke {valgt_frukt}.")

print(fruktskal)

# kiwi finnes i lista.
# banan finnes ikke fordi den er fjernet.
# Python skiller mellom store og små bokstaver.
# "Kiwi" og "kiwi" er forskjellige strenger.

# remove() fjerner et element basert på verdien.
# pop() bruker en indeks, ikke en streng.
# remove() gir ValueError hvis elementet ikke finnes.
# Med in sjekker vi om elementet finnes før vi fjerner det.

# valgt_frukt inneholder teksten som brukeren skriver inn.
# remove(valgt_frukt) fjerner den valgte frukten fra lista.