import pytest
import random as r 
def tri_fusion(list1: list[int], list2: list[int]) -> list[int]:
    """in: list1: list[int], list2: list[int]
       out: list[int]
    """
    assert  isinstance(list1,list) and  isinstance(list2,list)
    liste = list1+list2
    liste = sorted(set(liste),key=lambda n: n)
    assert isinstance(liste,list)
    return liste
@pytest.mark.parametrize("list1" ,[[r.randint(1,7) for i in range(0,12)]])
@pytest.mark.parametrize("list2" ,[[r.randint(5,25) for i in range(0,12)]])
def test_tri_fusion(list1: list[int], list2: list[int]) -> list[int]:
	print(tri_fusion(list1,list2))
	
