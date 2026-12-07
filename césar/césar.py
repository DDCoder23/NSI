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
def chiffre_cesar(message, cle):
    mess = ""
    for lettre in message:

        mess + chiffre_lettre(lettre,cle)
        
# print(chiffre_cesar("Bonjour",3))
def dechiffre_cesar(message_chiffre, cle):
    mess = ""
    for lettre in message_chiffre:
        mess + chiffre_lettre(lettre,-cle)
# print(dechiffre_cesar("Bonjour",3))
chifremment = chiffre_cesar(BONJOUR,3)
print(chifremment)
print(dechiffre_cesar(chifremment,3))
