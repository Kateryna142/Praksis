favoriter = ["Avatar", "Tor", "Rapuncel", "Argo"]
for film in favoriter:
    print(film)

favoriter.append("Harry Potter")
favoriter.append("Ringenes Herre")

for i in range(len(favoriter)):
    if favoriter[i] == "Harry Potter":
        print(i)

total = 0
while True: 
    valg = input("Skriv inn et tall: ")
    if valg == "STOPP":
        break

    total += int(valg)

print(f"Summen er {total}")