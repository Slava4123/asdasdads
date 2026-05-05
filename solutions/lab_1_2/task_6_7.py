"""Лабораторная работа №1.2, задания 6 и 7.

Задание 6:
Операнды арифметического выражения записаны в системах счисления 9 и 12:
    2y66x (в СС с основанием 9) + x0y1 (в СС с основанием 12)
Найти значения x и y, при которых выражение будет наименьшим и кратно 170.
Вычислить частное от деления на 170 в десятичной системе.

Задание 7:
Переписать выражения так, чтобы Python их понял:
1) |-a * sqrt(x + sqrt(y - sqrt(z)))|
2) Цепная дробь 1 / (1 + 1 / (2 + 1 / (3 + 1 / (4 + 1/5))))
"""

import math


def task_6() -> None:
    """Перебор всех допустимых x, y из [0, 8] (общий диапазон для 9 и 12)."""
    print("=== Задание 6 ===")
    candidates: list[tuple[int, int, int]] = []
    for x in range(9):
        for y in range(9):
            # 2y66x в СС 9
            n9 = 2 * 9**4 + y * 9**3 + 6 * 9**2 + 6 * 9 + x
            # x0y1 в СС 12
            n12 = x * 12**3 + 0 * 12**2 + y * 12 + 1
            total = n9 + n12
            if total % 170 == 0:
                candidates.append((total, x, y))

    if not candidates:
        print("  Решений не найдено")
        return

    candidates.sort()
    total, x, y = candidates[0]
    print(f"  Минимум: x={x}, y={y}")
    print(f"  Сумма:  2{y}66{x}_9 + {x}0{y}1_12 = {total}")
    print(f"  Частное на 170: {total // 170}")


def task_7_part_1() -> None:
    """Записать |-a * sqrt(x + sqrt(y - sqrt(z)))| на Python.

    Для проверки используем демонстрационные значения a, x, y, z.
    """
    print("=== Задание 7.1 ===")
    a, x, y, z = 2, 5, 4, 9

    # Корректная Python-запись:
    result = abs(-a * math.sqrt(x + math.sqrt(y - math.sqrt(z))))

    print(f"  При a={a}, x={x}, y={y}, z={z}")
    print(f"  |-a*sqrt(x + sqrt(y - sqrt(z)))| = {result}")
    print("  Python: abs(-a * math.sqrt(x + math.sqrt(y - math.sqrt(z))))")


def task_7_part_2() -> None:
    """Цепная дробь 1 / (1 + 1 / (2 + 1 / (3 + 1 / (4 + 1/5))))."""
    print("=== Задание 7.2 ===")
    value = 1 / (1 + 1 / (2 + 1 / (3 + 1 / (4 + 1 / 5))))
    print(f"  Цепная дробь = {value}")
    print(f"  Приближённо: {value:.6f}")
    print("  Python: 1 / (1 + 1 / (2 + 1 / (3 + 1 / (4 + 1/5))))")

    # Альтернативно через Fraction для точного значения:
    from fractions import Fraction
    exact = Fraction(1) / (
        1 + Fraction(1) / (
            2 + Fraction(1) / (
                3 + Fraction(1) / (
                    4 + Fraction(1, 5)
                )
            )
        )
    )
    print(f"  Точное значение (дробь): {exact}")


if __name__ == "__main__":
    task_6()
    print()
    task_7_part_1()
    print()
    task_7_part_2()
