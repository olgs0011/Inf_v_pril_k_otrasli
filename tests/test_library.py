# tests/test_library.py
import pytest
from src.library import fibonacci, bubble_sort, sieve

# --- fibonacci ---
@pytest.mark.parametrize("n, expected", [
    (0, []),            # граница
    (1, [0]),           # граница
    (2, [0, 1]),        # граница
    (5, [0, 1, 1, 2, 3])
])
def test_fibonacci_valid(n, expected):
    assert fibonacci(n) == expected

@pytest.mark.parametrize("bad", [-1, 2.5, "3", None])
def test_fibonacci_invalid(bad):
    with pytest.raises((TypeError, ValueError)):
        fibonacci(bad)

# --- bubble_sort ---
@pytest.mark.parametrize("src, expected", [
    ([], []),                       # граница: пусто
    ([1], [1]),                     # граница: длина 1
    ([3, 2, 1], [1, 2, 3]),
    ([1, 2, 3], [1, 2, 3]),
    ([-2, 5, -2, 0], [-2, -2, 0, 5]),
    ([3.5, 1.2, 1.2], [1.2, 1.2, 3.5]),
])
def test_bubble_sort_valid(src, expected):
    out = bubble_sort(src)
    assert out == expected
    assert src == src  # исходный список не меняется

@pytest.mark.parametrize("bad_seq", [
    ["a", 1], [None], [True, 1]  # bool запрещён
])
def test_bubble_sort_invalid(bad_seq):
    with pytest.raises(TypeError):
        bubble_sort(bad_seq)

# --- sieve ---
@pytest.mark.parametrize("n, expected", [
    (2, [2]),                       # граница
    (3, [2, 3]),                    # граница
    (10, [2, 3, 5, 7]),
    (30, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]),
])
def test_sieve_valid(n, expected):
    assert sieve(n) == expected

@pytest.mark.parametrize("bad", [0, 1, -5, "10", 3.14, None])
def test_sieve_invalid(bad):
    with pytest.raises((TypeError, ValueError)):
        sieve(bad)
