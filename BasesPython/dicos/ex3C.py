def compte_lettre(string:str):
    l = []
    lettres={}
    for lettre in string:
        l.append(lettre)
    l = set(l)
    for lettre in l:
        lettres[lettre] = string.count(lettre)

    return lettres
compte_lettre("e")