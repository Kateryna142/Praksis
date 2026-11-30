temperaturer = [12, 15, 18, 21, 14]
total = 0
for verdi in temperaturer:
    total += verdi

print(f"gjennomsnitt av temperatur er {total/len(temperaturer)}")
print(temperaturer[-1])

print("-" * 40)

teller = 5

while teller > 0:
    print(teller)
    teller -= 1

print("Kaffepause!")

print("-" * 40)

riktig_brukernavn = "michael"
riktig_passord = "python123"
while True:
    navn = input("Skriv brukernavnet ditt ")
    passord = input("Skriv passordet ditt ")
    if navn == riktig_brukernavn and passord == riktig_passord:
        print(f"Velkommen, {riktig_brukernavn}!")
        break
    else:
        print("Feil brukernavn eller passord. Prøv igjen.")
        
print("-" * 40)

riktig_brukernavn ="michael"
riktig_passord = "python123"
forsok = 0
innlogget = False

while forsok < 3:
    forsok += 1
    navn = input("Skriv brukernavnet ditt ")
    passord = input("Skriv passordet ditt ")
    if navn == riktig_brukernavn and passord == riktig_passord:
        print(f"Velkommen, {riktig_brukernavn}!") 
        innlogget = True
        break
    else:
        print(f"Feil. Du har {3 - forsok} forsøk igjen.")
if not innlogget:
    print("For mange feil forsøk. Kontoen er låst.")
