from __future__ import annotations
from typing import List
def bubble_sort(lista: List[int]) -> List[int]:
    """
    Bubble Sort (ordenamiento burbuja).
    Devuelve una NUEVA lista ordenada (no modifica la original).
    Complejidad: O(n^2) en promedio y peor caso.
    """
    a = lista[:]  # copia para no tocar la original
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a
def quicksort(lista: List[int]) -> List[int]:
    """
    Quicksort recursivo (divide y venceras).
    Devuelve una NUEVA lista ordenada (no modifica la original).
    Complejidad promedio: O(n log n)
    Peor caso: O(n^2) dependiendo del pivote.
    Aqui usamos pivote central para reducir la probabilidad del peor caso.
    """
    a = lista[:]  # copia para no tocar la original
    return _quicksort_rec(a)
def _quicksort_rec(a: List[int]) -> List[int]:
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    left = [x for x in a if x < pivot]
    mid = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return _quicksort_rec(left) + mid + _quicksort_rec(right)