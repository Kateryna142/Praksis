ukedager = ("mandag", "tirsdag", "onsdag", "torsdag",
            "fredag", "lørdag", "søndag")
print(ukedager)
print(ukedager[0])
print(ukedager[4])
print(len(ukedager))
for dag in ukedager:
    print(f"{dag}")
print("-" * 40)


pameldinger = ["Ada", "Linus", "Grace", "Ada",
               "Guido", "Linus", "Ada"]

print(len(pameldinger))

deltakere = set(pameldinger)
print(deltakere)
print(len(deltakere))

deltakere.add("Margaret")
deltakere.add("Grace")

print(deltakere)
print(len(deltakere))


print("Ada" in deltakere)

for navn in deltakere:
    print(f"Velkommen, {navn}!")