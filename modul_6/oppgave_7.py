priser = {"kaffe": 25, "rundstykke": 30,
          "suppe": 65, "eple": 10}
print(priser)
print(priser["rundstykke"])
priser["te"] = 20
priser["kaffe"] = 28
print(priser)
valg = input("Hva vil du kjøpe? ")
if valg in priser:
    print(f"{valg} koster {priser[valg]} kr.")
else:
    print(f"Beklager, vi har ikke {valg}.")

for noe in priser:
    print(noe) 

for rett, pris in priser.items():
    print(f"{rett}: {pris} kr")


