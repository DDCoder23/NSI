personnes = {
"Jean Dupond": {"taille": 178, "pays": "USA", "age": 31},
"Paul Martin": {"pays": "France", "age": 28, "taille": 180}
}
def noms(dico:dict):
    nom = []
    for noms in dico.keys():
        nom.append(noms)
    return nom
        
def age (dico:dict):
    ages = {}
    for noms, infos in dico.items():
        ages[noms] = infos.get("age", None)
    return ages
def moy(dico:dict):
    moy = 0
    for nom in dico.keys():

        m = personnes[nom].get("taille")
        
        moy += int(m)
    return moy/len(dico.keys())
moyenne= moy(personnes)
print(moyenne)
print(noms(personnes))
print(age(personnes))