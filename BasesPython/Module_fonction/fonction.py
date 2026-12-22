# erreur du test d'assertion => AssertionError
def plus_10_pour_cent(a):
 return(a*10/100)
if __name__== '__main__':
 a = 100
 print(f"{a} augmenté de 10% est égal à {plus_10_pour_cent(a)}")
 assert plus_10_pour_cent(100) == 110 , "erreur sur 100 augmenté de 10%"
