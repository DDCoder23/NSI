from Tri import trier
import pytest
@pytest.mark.parametrize("para", [[0,3,2],[0,3],[0,5,2,3,1],[2,3],None,[],5,5.5,"d"])
def test_tri(para):
    trier(para)