def division_euclidienne(a,b):
   
   try:
       q = a//b
       r = a%b
       print(q,r)
   except:
       print("les paramètres ne sont pas valides")

division_euclidienne("z",2)
division_euclidienne(5,2)
# On ne sais pas d'où vient l'erreur ni quel est le paramètres faux