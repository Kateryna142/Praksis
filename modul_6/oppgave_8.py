
priser = {"kaffe": 28, "rundstykke": 30,
          "suppe": 65, "eple": 10, "te": 20}

kurv = ["kaffe", "rundstykke", "kaffe", "brownie"]

total = 0

for varen in kurv:
    if varen in priser:
        total += priser[varen]
    else:
        print(f"{varen} finnes ikke på menyen.")
print(f"totalbeløpet er {total} kr.")
print("-" * 40)
def regn_total(kurv: list[str], priser: dict[str, int]) -> int:
    total = 0

    for varen in kurv:
        if varen in priser:
            total += priser[varen]
        else:
            print(f"{varen} finnes ikke på menyen.")

    return total

# Tester funksjonen med to ulike handlekurver.
kurv1 = ["kaffe", "rundstykke", "kaffe", "brownie"]
kurv2 = ["suppe", "te"]

print(regn_total(kurv1, priser))
print(regn_total(kurv2, priser))



from random import randint
tilfeldig_tall = randint(1, 100)

while True:
    tall = int(input("Gjett et tall: "))

    if tall > tilfeldig_tall:
        print("For høyt")
    elif tall < tilfeldig_tall:
        print("For lavt")
    else:
        print("Riktig!")
        break