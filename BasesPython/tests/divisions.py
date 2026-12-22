def division_euclidienne(a,b):
   '''
 in: dividende a:int, diviseur b: int
 out: q , u
 '''

   q=0
   assert isinstance(b,int) and  isinstance(a,int) , "le diviseur ou le dividende n'est pas entier"
   
   assert b>0
   while a>=b:
       a= a - b
       q +=1
   assert a<b , "le reste n'est pas "
   assert isinstance(q,int) and  isinstance(a,int)
   return(q,a)
def test_division_euclidienne():
   assert division_euclidienne(10, 4) == (2, 2) , "erreur sur 10/4"
   
   assert division_euclidienne(2, 10) == (0, 2) , "erreur sur 2/10"
   assert division_euclidienne(37, 3) == (12, 1)
if __name__ == "__main__":
   # on obtient erreur sur 10/2
   # après plus de message
   test_division_euclidienne()
   print(help(division_euclidienne))