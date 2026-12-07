###Exercice 0:
#On donne le dictionnaire "ListeCourse" qui associe un article à son prix et sa quantité dans la liste de course.

#0) écrire une fonction "EstDansLaListe"prenant en paramètre un article de la liste et le dictionnaire "ListeCourse" et qui renvoie True si l'article est dans la liste et False sinon.
#Par exemple: L'instruction EstDansLaListe("chocolat",ListeCourse) renvoie: True

#1) écrire une fonction "AfficheArticle" prenant en paramètre un article de la liste et le dictionnaire "ListeCourse" et qui affiche une phrase indiquant le prix et la quantité d'article.
# Par exemple: L'instruction afficheArticle("chocolat",ListeCourse) renvoie: il y a 3 articles chocolat au prix de 2.36 euros dans la liste

#2) écrire une fonction "SupprimeArticle" prenant en paramètre un nom d'article et le dictionnaire "ListeCourse" et qui supprime cet article de la liste et renvoie la liste de course.
# Par exemple: L'instruction SupprimeArticle("chocolat",ListeCourse) renvoie: {'savon': [0.56, 2], 'dentifrice': [1.78, 1]}
#L'instruction SupprimeArticle("beer",ListeCourse) renvoie: L'article n'est pas dans la liste

#3) écrire une fonction "AjouteArticle" prenant en paramètre un nom d'article du type string,son prix, sa quantité et le dictionnaire "ListeCourse" et qui ajoute cet article à la liste en renvoyant son nom son prix et sa quantité.
# Par exemple: L'instruction AjoutArticle("beer",1.2,12,ListeCourse) renvoie: il y a 12 articles beer au prix de 1.2 euros dans la liste

#4) écrire une fonction "ModifieQuantiteArticle" prenant en paramètre un nom d'article du type string, la quantité à ajouter ou à enlever et le dictionnaire "ListeCourse" et qui renvoie son nom son prix et sa quantité.
# Par exemple: L'instruction ModifieQuantiteArticle("chocolat",2,ListeCourse) renvoie: il y a 5 articles chocolat au prix de 2.36 euros dans la liste
#L'instruction ModifieQuantiteArticle("brosse",2,ListeCourse) renvoie: L'article n'est  pas dans la liste

ListeCourse = {"chocolat":[2.36,3],"savon":[0.56,2],"dentifrice":[1.78,1]}
def EstDansLaListe(clé,dico):
    return True if dico.get(clé) else False
print(EstDansLaListe("chocolat",ListeCourse))
print(EstDansLaListe("cacao",ListeCourse))
def AfficheArticle(clé,dico):
    art = dico[clé][1]
    p = dico[clé][0]
    return art,p,clé
art,p,clé=AfficheArticle("chocolat",ListeCourse)
print(f"il y a {art} articles {clé} au prix de {p} euros dans la liste")
def SupprimeArticle(clé,dico):
    del dico[clé]
    return dico
print(SupprimeArticle("chocolat",ListeCourse))
def AjouteArticle(art,p,q,dico=ListeCourse):
    dico[str(art)] = [p,q]
    return f"Il y a {q} articles {str(art)} au prix de {p}€ dans la liste "
print(AjouteArticle("beer",1.2,12))
def ModifieQuantiteArticle(art,q,dico=ListeCourse):
    if EstDansLaListe(art,dico):
        qu=dico.get(art)
        qu[1] += q
        dico[art]= qu
        return f"il y a {qu[1]} articles {art} au prix de {qu[0]} dans la liste"
    else:
        return "l'article n'est pas dans la liste"
###Exercice 1
#On définit le dictionnaire ci-dessous, écrire une fonction  "Lieu" prenant en paramètres un couple de coordonnées GPS et le dictionnaire ci-dessous et renvoyant le nom du lieu correspondant.
#La fonction "Lieu"  doit tolérer une précision au dix-millième de degré. Si les coordonnées sont (37.02311, -8.9966) la fonction doit renvoyer "Fortaleza de São Vicente".


positions = {}
positions[(48.853585, 2.301490)] = "Paris"
positions[(11.611358, 43.147752)] = "Djibouti"
positions[(37.023113, -8.996601)] = "Fortaleza de São Vicente"
positions[(7.677989, -5.025387)] = "Bouaké"
def Lieu(c,dico=positions):
    c1,c2=c
    for gps, lieu in dico.items():
        x,y=gps
        if abs(c1-x)<=0.00001 or abs(c2-y)<=0.00001:
            return lieu
print(Lieu((37.02311, -8.9966)))



###Exercice 2

#Une base de données de livres disponible dans une petite bibliothèque est la suivante :
LivresBD = {'Les miserables':('Victor Hugo', 5),'Le dernier des Mohicans' :('James F. Cooper', 0),'Un animal doue de raison' : ('Robert Merle', 6),'Le grand Meaulnes' :('Alain Fournier', 1),'Notre-dame de Paris' :('Victor Hugo', 4),'Les comtemplations' :('Victor Hugo', 0) }


#Recopier le dictionnaire LivresBD  qui sera utilisé pour tester les fonctions produites dans les questions suivantes.

#0) Définir une fonction "livres" qui, étant donne une base de livres du modèle précédent, retourne l'ensemble des noms des livres de cette base. Tester sa fonction sur le dictionnaire LivresBD
#1) Définir une fonction "recherche" qui prend en paramètre une base de livres du modèle précédent et un titre de livre, et retourne True si le livre est présent dans cette base et False sinon. Tester sa fonction sur le dictionnaire LivresBD
#2) Définir une fonction "dispo" qui, étant donne une base de livres ..., retourne l'ensemble des livres empruntables. Tester sa fonction sur le dictionnaire LivresBD
#3) Définir une fonction livres_de qui, etant donne un nom d'auteur et une base de Livres ..., retourne l'ensemble des titres de livres ecrits par cet auteur.Tester sa fonction sur le dictionnaire LivresBD
def livres(dico):
    return list(dico.keys())
print(livres(LivresBD))
def recherche(bb,titre):
    if titre in bb.keys():
        return True
    else:
        return False
print(recherche(LivresBD,"Les miserables"))
def dispo(livres):
    dispo = {}
    for livre,infos in livres.items():
        exemplaires = infos[1]
        if exemplaires:
            dispo[livre] = exemplaires
    return dispo
print(dispo(LivresBD))
            
    
