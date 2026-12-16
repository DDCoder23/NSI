#!/usr/bin/env python3
 


import pytest
import random as r
para = [list(range(r.randint(0,3),r.randint(5,7))) for a in range(r.randint(1,8))] 
@pytest.mark.parametrize("prix", [0, 2, 3,5,7,8,9])
@pytest.mark.parametrize("para", para)
def test_billet(para,prix):
    pr = 0
    for p in para:
        if p < prix:
            pr +=1
    if pr >= 3:
        print("Arnaque")
    else:
        print("Ok bon voyage, bisous, n'oublie pas de m'envoyer des photos!")
