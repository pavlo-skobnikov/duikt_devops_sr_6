from src.main.app import add

# `add` - simple tests.
def test_add_positive_numbers():
    assert add(2, 3) == 5
    assert add(240, 180) == 420
    assert add(1000, 337) == 1337

def test_add_negative_numbers():
    assert add(-5, -3) == -8
    assert add(-10, -20) == -30
    assert add(-85, -15) == -100


