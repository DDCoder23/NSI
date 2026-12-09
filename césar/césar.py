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
    if "A" <= l.upper() <= "Z":
        pos = (ord(l.upper()) - ord("A") + cle) % 26
        return chr(ord("A") + pos)
    return l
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
chifremment = chiffre_cesar("BONJOUR",3)
print(chifremment)
print(dechiffre_cesar(chifremment,3))
def trouve_cle(message_chiffre):
    ocu = compter_occurrences(message_chiffre)
    maj = caractere_majoritaire(ocu)
    return dechiffre_cesar(maj)
print(trouve_cle("GFD"))
def casse_cesar(message_chiffre):
    cle = trouve_cle(message_chiffre)
    plain_text = dechiffre_cesar(message_chiffre, cle)
    return plain_text
def lettres_triees ( dico ) :
    return sorted ( dico . items () , key = lambda x : x [1] , reverse = True) 
def frequences_texte(texte):
    co = compter_occurrences(texte)
    return lettres_triees(co)
def decalage_lettre(c):
    
    if "A" <= c.upper() <= "Z":
        return ord(c) - ord("A")
def chiffre_vigenere(message, cle):
    cle_maj = cle.upper()
    resultat = []
    index_cle = 0

    for lettre in message:
        maj = lettre.upper()
        if "A" <= maj <= "Z":
            pos = ord(maj) - ord("A")
            dec = decalage_lettre(cle_maj[index_cle % len(cle_maj)])
            nouvelle_pos = (pos + dec) % 26
            resultat.append(chr(ord("A") + nouvelle_pos))
            index_cle += 1
        else:
            resultat.append(lettre)

    return "".join(resultat)