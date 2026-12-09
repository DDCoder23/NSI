def compter_occurrences(chaine):
    dico = {}
    for caractere in chaine:
        if caractere in dico:
            dico[caractere]+=1
        else:
            dico[caractere]=1
    return dico
dico = compter_occurrences ("Bonjour")
# TEST
# print(dico)


def caractere_majoritaire(dico):
    ocurrence= 0
    carat = ""
    for carate in dico.items():
        if carate [1]> ocurrence:
            ocurrence =  carate [1]
            carat = carate[0]
    return carat, ocurrence
# TEST 
# print(caractere_majoritaire (dico))
