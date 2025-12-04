from src.main.app import add, is_even


# `add` - simple tests.
def test_add_positive_numbers():
    assert add(2, 3) == 5
    assert add(240, 180) == 420
    assert add(1000, 337) == 1337

def test_add_negative_numbers():
    assert add(-5, -3) == -8
    assert add(-10, -20) == -30
    assert add(-85, -15) == -100

# `is_even` - simple tests.
def test_is_even_with_even_numbers():
    assert is_even(2) is True
    assert is_even(0) is True
    assert is_even(-4) is True

def test_is_even_with_odd_numbers():
    assert is_even(3) is False
    assert is_even(-1) is False
    assert is_even(99) is False


