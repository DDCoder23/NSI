from tkinter import *
from math import *

# définition de l'action à effectuer si l'utilisateur actionne le bouton valider
def evaluer():
    #récupération du texte dans le widget entree
    calcul = entree.get()
    #calcul correspondant au texte
    result = eval(calcul)
    #on efface tout ce qu'il y a dans le widget entree
    entree.delete(0,END)
    #on place le résultat dans le widget entree
    entree.insert(INSERT,"Résultat = " + str(result))

# ----- Programme principal : -----
fenetre = Tk()
fenetre.geometry("300x150")

#création du texte de notice
notice = Label(fenetre, text = "Ecrire votre calcul et valider", bg="red")

#création de la fenêtre d'entrée du calcul
entree = Entry(fenetre)

#création du bouton de validation qui lance la fonction evaluer
valide = Button(fenetre, text = "valider",  font = "arial", command = evaluer)

#affichage des 3 objets sur la fenêtre
notice.pack()
entree.pack()
valide.pack()


#affichage de la fenetre
fenetre.mainloop()




