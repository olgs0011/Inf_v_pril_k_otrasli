# src/library.py
"""
Учебная библиотека:
- fibonacci(n): n первых чисел Фибоначчи (начиная с 0).
- bubble_sort(seq): пузырьковая сортировка, возвращает отсортированную копию.
- sieve(n): решето Эратосфена, простые числа <= n.

Контракты:
- fibonacci: n — int, n >= 0. TypeError для не-int, ValueError для n < 0.
- bubble_sort: seq — итерируемое из чисел (int/float), bool запрещён. TypeError иначе.
- sieve: n — int, n >= 2. TypeError для не-int, ValueError для n < 2.
"""
from typing import Iterable, List


def fibonacci(n: int) -> List[int]:
    if not isinstance(n, int):
        raise TypeError("n must be int")
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return []
    if n == 1:
        return [0]
    a, b = 0, 1
    out = [0, 1]
    for _ in range(2, n):
        a, b = b, a + b
        out.append(b)
    return out


def _is_number(x) -> bool:
    # bool — подкласс int, но в этой задаче считаем его нечислом
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def bubble_sort(seq: Iterable) -> List[float]:
    data = list(seq)
    if not all(_is_number(x) for x in data):
        raise TypeError("all elements must be numbers (int/float) and not bool")
    res = data.copy()
    n = len(res)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if res[j] > res[j + 1]:
                res[j], res[j + 1] = res[j + 1], res[j]
                swapped = True
        if not swapped:
            break
    return res


def sieve(n: int) -> List[int]:
    if not isinstance(n, int):
        raise TypeError("n must be int")
    if n < 2:
        raise ValueError("n must be >= 2")
    flags = [True] * (n + 1)
    flags[0] = flags[1] = False
    p = 2
    while p * p <= n:
        if flags[p]:
            for m in range(p * p, n + 1, p):
                flags[m] = False
        p += 1
    return [i for i, ok in enumerate(flags) if ok]
