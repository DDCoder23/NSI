from divisions import division_euclidienne
# la fonction division_euclidienne est importée du fichier divisions
def test_division_euclidienne():
    assert division_euclidienne(10, 4) == (2, 2) , "erreur sur 10/2"
    assert division_euclidienne(2, 10) == (0, 2) , "erreur sur 2/10"
    assert division_euclidienne(37, 3) == (12, 1)
test_division_euclidienne()
