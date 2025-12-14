from typing import List, Tuple

def is_full_connected(v: int, r: int, links: List[Tuple[int, int]]) -> bool:
    """
    Проверяет, является ли граф полносвязным.
    """
    if v <= 0:
        return False
    expected_edges = v * (v - 1) // 2
    if r != expected_edges:
        return False

    edge_set = set()
    for a, b in links:
        if a == b:
            return False  # петли недопустимы
        edge_set.add((min(a, b), max(a, b)))

    return len(edge_set) == expected_edges