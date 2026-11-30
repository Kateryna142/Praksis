telefonkatalog = {
    "46321793": "Ola Nordmann",
    "41295756": "Kari Nordmann",
    "97613654": "Jane Doe"
}
def hent_navn(telefonnummer: str) -> str:
    return telefonkatalog[telefonnummer]
def legg_til(telefonnummer: str, navn: str):
    telefonkatalog[telefonnummer] = navn
def endre_navn(telefonnummer: str, navn: str):
    telefonkatalog[telefonnummer] = navn
def slett_kontakt(telefonnummer: str):
    del telefonkatalog[telefonnummer]


print(telefonkatalog)
print(hent_navn("46321793"))
legg_til("12345678", "Anna Hansen")
print(telefonkatalog)
endre_navn("41295756", "Kari Hansen")
print(telefonkatalog)
slett_kontakt("97613654")
print(telefonkatalog)