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

# `add` - parameterized tests.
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

# `add` - tests using fixtures.
@pytest.fixture
def positive_numbers():
    return [(1, 2), (3, 4), (5, 6)]

def test_add_multiple(positive_numbers):
    for a, b in positive_numbers:
        assert add(a, b) == a + b

@pytest.fixture
def negative_numbers():
    return [(-1, -2), (-3, -4), (-5, -6)]

def test_add_multiple_negatives(negative_numbers):
    for a, b in negative_numbers:
        assert add(a, b) == a + b

# `is_even` - simple tests.
def test_is_even_with_even_numbers():
    assert is_even(2) is True
    assert is_even(0) is True
    assert is_even(-4) is True

def test_is_even_with_odd_numbers():
    assert is_even(3) is False
    assert is_even(-1) is False
    assert is_even(99) is False

# `is_even` - parameterized tests.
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

# `is_even` - tests using fixtures.
@pytest.fixture
def even_numbers():
    return [2, 4, 6]

def test_all_even(even_numbers):
    all(map(is_even, even_numbers))

@pytest.fixture
def odd_numbers():
    return [1, 3, 5]

def test_all_odd(odd_numbers):
    all(not is_even(num) for num in odd_numbers)
