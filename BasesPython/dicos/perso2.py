persos = [{"prenom": "Bilbo", "nom":"Baggins", "age": 111},
{"prenom": "Frodo", "nom":"Baggins", "age": 33},
{"prenom": "Sam", "nom":"Gamgee", "age": 21}]
print(f"Je suis {persos[1].get("prenom")} et avec mes {persos[1].get("age")} et je suis plus jeune que {persos[0].get("nom")} ")
print()
print("------------")
for perso in persos:
    for key, value in perso.items():
        print(f"{key} -> {value}")
    print("------------")