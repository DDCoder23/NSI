def compter_occurrences(chaine):
    lettres = [lettre for lettre in chaine]
    lettres = set(lettres)
    dico = {}
    for lettre in lettres:
        dico[lettre] = chaine.count(lettre)
    return dico
dico = compter_occurrences(" Bonjour et bienvenue !")
print(dico)
def caractere_majoritaire(dico):
    ocu = 0
    cara = ""
    for lettre in dico.items():
        if lettre[1] > ocu:
            ocu = lettre[1]
            cara = lettre[0]
    return cara
print(caractere_majoritaire(dico))
def chiffre_lettre(l, cle):
    return (chr(ord(l.upper())+cle))
print(chiffre_lettre("f",5))