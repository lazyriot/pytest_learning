import pytest

def dvision(a:int, b:int):
    return a/b
@pytest.mark.parametrize("a,b,boolval", [(10,2, 5), (20,4, 5), (30,5, 6)])

def test_dvision(a,b, boolval):
    assert dvision(a,b) == boolval

def test_zero():
    with pytest.raises(ZeroDivisionError):
        dvision(2, 0)


@pytest.mark.slow
def test_slow():
    result = sum(range(100))
    assert result>100


        # Run only slow tests: 
        # pytest -m slow

        # Run everything except slow tests:
        # pytest -m "not slow"
