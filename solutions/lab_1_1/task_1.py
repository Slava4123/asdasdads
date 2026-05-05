"""Лабораторная работа №1, Задание 1 — практические задания по выводу рисунков из символов.

Каждая функция variant_NN реализует свой вариант. Внизу — диспетчер,
который запускает все варианты по очереди (или один заданный аргументом).
Чтобы запустить конкретный вариант: python task_1.py 5
Чтобы запустить все:                python task_1.py
"""

import sys


def variant_01() -> None:
    """1. Лесенка с отступами — каждое следующее слово отступает на 6 пробелов."""
    words = ["Мама", "мыла", "раму"]
    for i, w in enumerate(words):
        print(" " * (6 * i) + w)


def variant_02() -> None:
    """2. Пирамида из букв 'А' — нарастающее количество букв в строке."""
    letter = "А"
    for i in range(1, 6):
        print(letter * (2 * i - 1))


def variant_03() -> None:
    """3. Ромб из символа '*' — 5 рядов вверх + 4 ряда вниз, центрирован."""
    ch = "*"
    n = 5
    for i in range(1, n + 1):
        print((ch * (2 * i - 1)).center(2 * n - 1))
    for i in range(n - 1, 0, -1):
        print((ch * (2 * i - 1)).center(2 * n - 1))


def variant_04() -> None:
    """4. Флаг — 3 строки '*' и 3 строки '='."""
    for _ in range(3):
        print("*" * 5)
    for _ in range(3):
        print("=" * 5)


def variant_05() -> None:
    """5. Ёлочка из звёздочек заданной высоты."""
    height = 4
    for i in range(1, height + 1):
        print(("*" * (2 * i - 1)).center(2 * height - 1))


def variant_06() -> None:
    """6. Шахматная доска 8x8 из символов '#' и пробелов."""
    for row in range(8):
        line = ""
        for col in range(8):
            line += "#" if (row + col) % 2 == 0 else " "
        print(line)


def variant_07() -> None:
    """7. Волна из букв: А, ВВ, СС, ДД, ЕЕ."""
    waves = [("А", 1), ("В", 2), ("С", 2), ("Д", 2), ("Е", 2)]
    for letter, count in waves:
        print(letter * count)


def variant_08() -> None:
    """8. Треугольник с числами: каждая строка состоит из повторённой её цифры."""
    for i in range(1, 5):
        print(str(i) * i)


def variant_09() -> None:
    """9. Зигзаг из звёздочек — '*' прыгает влево-вправо."""
    width = 7
    positions = [0, 3, 0, 3, 0]
    for pos in positions:
        print(" " * pos + "*")


def variant_10() -> None:
    """10. Лестница с цифрами: 1, 22, 333, 4444."""
    for i in range(1, 5):
        print(str(i) * i)


def variant_11() -> None:
    """11. Рамка из символов — прямоугольная рамка 6x6 из '*'."""
    width, height = 6, 6
    print("*" * width)
    for _ in range(height - 2):
        print("*" + " " * (width - 2) + "*")
    print("*" * width)


def variant_12() -> None:
    """12. Спираль из букв: пять блоков по 5 букв (упрощённая интерпретация)."""
    rows = [
        "ABCDE",
        "FKLMG",
        "JIHNH",
        "JIOPG",
        "EDCBA",
    ]
    for r in rows:
        print(r)


def variant_13() -> None:
    """13. Шахматный узор — три строки '#' с разрежением."""
    print("# " * 11)
    print("    " + "# " * 3)
    print("# " * 7)


def variant_14() -> None:
    """14. Волна с отступами: A, B B, CC (упрощённая интерпретация)."""
    print("A")
    print("B B")
    print("CC")
    print(" D")
    print(" D")
    print("  E")
    print("  E")


def variant_15() -> None:
    """15. Лестница с пробелами — '*' с увеличивающимся отступом."""
    for i in range(4):
        print(" " * i + "*")


def variant_16() -> None:
    """16. Треугольник с отступами — равнобедренный из звёздочек."""
    n = 5
    for i in range(1, n + 1):
        print(" " * (n - i) + "*" * (2 * i - 1))


def variant_17() -> None:
    """17. Пирамида с числами: 1, 222, 33333, 4444444, 555555555 (нечётные количества)."""
    for i in range(1, 6):
        digit = str(i)
        line = digit * (2 * i - 1)
        print(line.center(9))


def variant_18() -> None:
    """18. Ромб с буквами: A / БББ / ВВВВВ / ГГГГГГГ / ДДДДДДДДД и обратно."""
    letters = "АБВГД"
    n = len(letters)
    for i in range(n):
        line = letters[i] * (2 * i + 1)
        print(line.center(2 * n - 1))
    for i in range(n - 2, -1, -1):
        line = letters[i] * (2 * i + 1)
        print(line.center(2 * n - 1))


def variant_19() -> None:
    """19. Волна с символами: чередование *, #, @ в форме волны."""
    pattern = "*#@#*"
    for ch in pattern:
        print(ch)


def variant_20() -> None:
    """20. Спираль с отступами — упрощённая раскладка букв."""
    rows = [
        "AAAAA",
        "    A",
        "BBBBB",
        "B    ",
        "BBBBB",
    ]
    for r in rows:
        print(r)


VARIANTS = {i: globals()[f"variant_{i:02d}"] for i in range(1, 21)}


def main() -> None:
    if len(sys.argv) == 2:
        n = int(sys.argv[1])
        print(f"=== Вариант {n}: {VARIANTS[n].__doc__.splitlines()[0]} ===")
        VARIANTS[n]()
        return
    for n, fn in VARIANTS.items():
        print(f"\n=== Вариант {n}: {fn.__doc__.splitlines()[0]} ===")
        fn()


if __name__ == "__main__":
    main()
