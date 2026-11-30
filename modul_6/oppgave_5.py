print("-" * 40)

riktig_brukernavn ="michael"
riktig_passord = "python123"
innlogget = False

for forsok in range(3):
    navn = input("Skriv brukernavnet ditt ")
    passord = input("Skriv passordet ditt ")
    if navn == riktig_brukernavn and passord == riktig_passord:
        print(f"Velkommen, {riktig_brukernavn}!") 
        innlogget = True
        break
    else:
        print(f"Feil. Du har {2 - forsok} forsøk igjen.")
if not innlogget:
    print("For mange feil forsøk. Kontoen er låst.")


