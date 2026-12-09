taille_pokemons = {'Bulbizarre':70,'Herbizarre':100,'Abo':200,'Jungko':170}
maxi = taille_pokemons['Bulbizarre']
for key, value in taille_pokemons.items():
    print(f"{key} mesure {value} cm")
    if value > maxi:
        maxi = value
        po = key
print(f"Le pokemon le plus grand est {po} avec {maxi}cm")