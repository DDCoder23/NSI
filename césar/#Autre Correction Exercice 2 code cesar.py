#Exercice 2
def chiffre_lettre(l, cle):
    l_maj = l.upper()
    return chr((ord(l_maj) - ord("A") + cle) % 26 + ord("A"))

# TEST
#print(chiffre_lettre("l", 3))

def chiffre_cesar(message, cle: int):
    resultat=""
    for i in message:
        if i.isupper():
            nvlle_po =chiffre_lettre(i,cle) 
            resultat+= nvlle_po
        else:
            resultat+= i
    return resultat
#TEST
#print(chiffre_cesar("BONJOUR", 1))

def dechiffre_cesar(message, cle: int):
    resultat=""
    for i in message:
        if i.isupper():
            nvlle_po =chiffre_lettre(i,-cle )
            resultat+= nvlle_po
        else:
            resultat+= i
    return resultat
#TEST
#print(dechiffre_cesar("CPOKPVS", 1))