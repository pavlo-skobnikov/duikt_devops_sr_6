import pytest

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

@pytest.mark.parametrize(
    "first_addend, second_addend, expected_sum",
    [
        (0, 0, 0),
        (1, -1, 0),
        (-2, 2, 0),
        (123, 456, 579),
        (-50, 25, -25),
    ]
)
def test_add_parameterized(first_addend, second_addend, expected_sum):
    assert add(first_addend, second_addend) == expected_sum

# `is_even` - simple tests.
def test_is_even_with_even_numbers():
    assert is_even(2) is True
    assert is_even(0) is True
    assert is_even(-4) is True

def test_is_even_with_odd_numbers():
    assert is_even(3) is False
    assert is_even(-1) is False
    assert is_even(99) is False

@pytest.mark.parametrize(
    "value, expected_result",
    [
        (10, True),
        (15, False),
        (22, True),
        (37, False),
        (0, True),
        (-8, True),
        (-13, False),
    ]
)
def test_is_even_parameterized(value, expected_result):
    assert is_even(value) is expected_result


