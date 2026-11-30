favoritter = ["spil", "tor", "lopp", "kub"]
for favoritt in favoritter:
    #print(favoritt)
    print(f"Jeg anbefaler {favoritt}!")
    print("Ferdig med lista!")
print("Ferdig med lista!")

for tall in range(5):
    print(tall)

tall = int(input("Skriv tall: "))
for i in range(1, 11):
    print(f"{i} x {tall} = {i * tall}")

utgifter = [45, 30, 62, 28, 55]
total = 0

for belop in utgifter:
    total += belop

print(f"Denne uka brukte du {total} kr i kantina.")
print(f"gjennomsnitt per dag {total/len(utgifter)} kroner")

for tall in range(0, 20, 5):
    print(tall)