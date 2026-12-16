import pytest
def pointure(A,B):
	return abs(abs(A)-abs(B))
@pytest.mark.parametrize("A" ,[i for i in range(0,41)])
@pytest.mark.parametrize("B" ,[i for i in range(0,41)])
def test_pointure(A,B):
	p = pointure(A,B)
	print(p) 
	
