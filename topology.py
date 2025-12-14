from enum import Enum
from typing import List, Tuple
from collections import Counter, deque


def is_full_connected(v: int, r: int, links: List[Tuple[int, int]]) -> bool:
    if v <= 0:
        return False
    expected_edges = v * (v - 1) // 2
    if r != expected_edges:
        return False

    edge_set = set()
    for a, b in links:
        if a == b:
            return False
        edge_set.add((min(a, b), max(a, b)))

    return len(edge_set) == expected_edges


def _is_connected(v: int, links: List[Tuple[int, int]]) -> bool:
    """Проверяет связность графа."""
    if v == 0:
        return True

    graph = {i: [] for i in range(1, v + 1)}
    for a, b in links:
        graph[a].append(b)
        graph[b].append(a)

    visited = set()
    queue = deque([1])
    visited.add(1)

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return len(visited) == v


class ConnectionType(Enum):
    TIRE = 1   # шина
    RING = 2   # кольцо
    STAR = 3   # звезда


def connection_type(v: int, r: int, links: List[Tuple[int, int]]) -> int:
    if v <= 4 or r <= 3:
        raise ValueError("Требуется V > 4 и R > 3 согласно условию задачи.")

    for a, b in links:
        if not (1 <= a <= v and 1 <= b <= v):
            raise ValueError(f"Некорректная вершина в связи: ({a}, {b})")

    # Проверка связности
    if not _is_connected(v, links):
        raise ValueError(
            "Граф несвязный. Все известные топологии (шина, кольцо, звезда) "
            "требуют связности."
        )

    degree = [0] * (v + 1)
    for a, b in links:
        degree[a] += 1
        degree[b] += 1

    deg_counts = Counter(degree[1:])

    # Звезда
    if deg_counts.get(v - 1, 0) == 1 and deg_counts.get(1, 0) == v - 1:
        return ConnectionType.STAR.value
    # Кольцо
    if deg_counts.get(2, 0) == v:
        return ConnectionType.RING.value
    # Шина
    if deg_counts.get(1, 0) == 2 and deg_counts.get(2, 0) == v - 2:
        return ConnectionType.TIRE.value

    raise ValueError(
        "Не удалось определить тип топологии: граф не соответствует "
        "ни шине, ни кольцу, ни звезде."
    )


def main():
    examples = [
        # Пример из задания: полносвязная сеть
        {
            "v": 5,
            "r": 10,
            "links": [
                (1, 2), (1, 3), (1, 4), (1, 5),
                (2, 3), (2, 4), (2, 5),
                (3, 4), (3, 5),
                (4, 5)
            ]
        },
        # Шина
        {"v": 5, "r": 4, "links": [(1, 2), (2, 3), (3, 4), (4, 5)]},
        # Кольцо
        {
            "v": 6,
            "r": 6,
            "links": [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)]
        },
        # Звезда
        {"v": 5, "r": 4, "links": [(1, 2), (1, 3), (1, 4), (1, 5)]},
        # Несвязный граф — ошибка
        {"v": 5, "r": 4, "links": [(1, 2), (2, 3), (3, 1), (4, 5)]}
    ]

    print("=" * 40)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ АНАЛИЗАТОРА ТОПОЛОГИЙ СЕТЕЙ")
    print("=" * 40)
    print()

    for i, ex in enumerate(examples, 1):
        v, r, links = ex["v"], ex["r"], ex["links"]
        print(f"Пример {i}:")
        print(f"Граф: V={v}, R={r}")
        print(f"Рёбра: {links}")

        try:
            if is_full_connected(v, r, links):
                print("Топология: Полносвязная сеть")
            else:
                code = connection_type(v, r, links)
                name = {1: "Шина", 2: "Кольцо", 3: "Звезда"}.get(code,
                                                                  "Неизвестно")
                print(f"Топология: {name}")
        except Exception as e:
            print(f"Топология: ОШИБКА — {e}")

        print("-" * 40)


if __name__ == "__main__":
    main()