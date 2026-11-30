
def regn_total(priser: list[int]) -> int:
    total = 0
    for pris in priser:
        total += pris
    return total

utgifter = [45, 30, 62, 28]
totalbeløpet = regn_total(utgifter)
print(totalbeløpet)

def summer_tall(priser: list[int]) -> int:
    total = 0
    for pris in priser:
        total += pris
    return total

tall = [10, 20, 30, 40]
print(summer_tall(tall))

def summer_partall(priser: list[int]) -> int:
    total = 0
    for pris in priser:
        if pris % 2 == 0:
            total += pris
    return total

tall = [3, 8, 5, 12, 7, 4]
print(summer_partall(tall))


def regn_totall(priser: dict[str, int]) -> int:
    total = 0
    for vare, pris in priser.items():
        if pris > 50:
            total += pris
    return total

priser = {
    "kaffe": 28,
    "suppe": 65,
    "salat": 85,
    "te": 20
}
print(regn_totall(priser))

telefonkatalog = {"46321793": "Ola Nordmann", 
    "41295756": "Kari Nordmann", "97613654": "Jane Doe"}
def hentet_navn(telefonnummer: str) -> str:
    return telefonkatalog[telefonnummer]
def legge_til(telefonnummer: str, kontakt: str):
    telefonkatalog[telefonnummer] = kontakt
def endre_navn(telefonnummer: str, kontakt: str):
    telefonkatalog[telefonnummer] = kontakt
def slett_navn(telefonnummer: str):
     del telefonkatalog[telefonnummer]

print(telefonkatalog)
print(hentet_navn("46321793"))
print(legge_til("46321883", "Alex Mop"))
print(telefonkatalog)
print(endre_navn("97613654", "Jane Kart"))
print(telefonkatalog)
print(slett_navn("41295756"))
print(telefonkatalog)