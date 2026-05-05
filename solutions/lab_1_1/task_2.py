"""Лабораторная работа №1, Задание 2 — продолжение практических заданий по выводу рисунков из символов."""

import sys


def variant_01() -> None:
    """1. Ёлочка из букв 'А' — четыре яруса с центрированием."""
    n = 4
    for i in range(1, n + 1):
        print(("А" * (2 * i - 1)).center(2 * n - 1))


def variant_02() -> None:
    """2. Ромб из символов — 5 ярусов вверх и 4 вниз."""
    n = 5
    for i in range(1, n + 1):
        print(("*" * (2 * i - 1)).center(2 * n - 1))
    for i in range(n - 1, 0, -1):
        print(("*" * (2 * i - 1)).center(2 * n - 1))


def variant_03() -> None:
    """3. Флаг из букв — 2 ряда 'Б', 2 ряда 'С', 2 ряда 'К'."""
    for letter in "БСК":
        for _ in range(2):
            print(letter * 5)


def variant_04() -> None:
    """4. Пирамидка с числами — 1, 222, 33333, 4444444, 555555555 (нечётные количества)."""
    n = 5
    for i in range(1, n + 1):
        print((str(i) * (2 * i - 1)).center(2 * n - 1))


def variant_05() -> None:
    """5. Шахматная доска 8x8 из '#' и пробелов."""
    for row in range(8):
        line = "".join("#" if (row + col) % 2 == 0 else " " for col in range(8))
        print(line)


def variant_06() -> None:
    """6. Волна из символов: *, **, **, **, * с центрированием."""
    pattern = [1, 2, 2, 2, 1]
    width = max(pattern) * 2 - 1
    for count in pattern:
        print(("*" * count).center(width))


def variant_07() -> None:
    """7. Треугольник с буквами: А, ВВ, ССС, ДДДД, ЕЕЕЕЕ."""
    letters = "АВСДЕ"
    for i, letter in enumerate(letters, start=1):
        print(letter * i)


def variant_08() -> None:
    """8. Звезда из символов — ромб 7-уровневый из '*' (4 строки вверх + 3 вниз)."""
    n = 4
    for i in range(1, n + 1):
        print(("*" * (2 * i - 1)).center(2 * n - 1))
    for i in range(n - 1, 0, -1):
        print(("*" * (2 * i - 1)).center(2 * n - 1))


def variant_09() -> None:
    """9. Лестница из букв: А, ББ, ВВВ, ГГГГ, ДДДДД."""
    letters = "АБВГД"
    for i, letter in enumerate(letters, start=1):
        print(letter * i)


def variant_10() -> None:
    """10. Крест из символов — горизонтальная и вертикальная полосы."""
    size = 5
    for r in range(size):
        line = ""
        for c in range(size):
            line += "*" if r == size // 2 or c == size // 2 else " "
        print(line)


def variant_11() -> None:
    """11. Ёлочка с цифрами: 1, 222, 33333, 4444444, 555555555 (нечётные количества)."""
    n = 5
    for i in range(1, n + 1):
        print((str(i) * (2 * i - 1)).center(2 * n - 1))


def variant_12() -> None:
    """12. Ромб с буквами: А, БББ, ВВВВВ, ГГГГГГГ, ДДДДДДДДД и обратно."""
    letters = "АБВГД"
    n = len(letters)
    for i in range(n):
        line = letters[i] * (2 * i + 1)
        print(line.center(2 * n - 1))
    for i in range(n - 2, -1, -1):
        line = letters[i] * (2 * i + 1)
        print(line.center(2 * n - 1))


def variant_13() -> None:
    """13. Шахматный узор '#' — 3 строки разной плотности."""
    print("# " * 11)
    print("   " + "# " * 3)
    print("# " * 7)


def variant_14() -> None:
    """14. Волна с отступами: А, ББ, ВВ, ГГ, ДД, каждая со сдвигом."""
    rows = [("А", 1), ("Б", 2), ("В", 2), ("Г", 2), ("Д", 2)]
    for i, (letter, count) in enumerate(rows):
        print(" " * i + letter * count)


def variant_15() -> None:
    """15. Спираль из символов — упрощённая прямоугольная спираль."""
    rows = [
        "ААААА",
        "    А",
        "ББББА",
        "Б   А",
        "ББББА",
    ]
    for r in rows:
        print(r)


def variant_16() -> None:
    """16. Треугольник с пробелами — лесенка из '*' с возрастающим отступом."""
    n = 5
    for i in range(n):
        print(" " * i + "*" * (n - i))


def variant_17() -> None:
    """17. Пирамидка с буквами: А, ББ, ВВВ, ГГГГ, ДДДДД с центрированием."""
    letters = "АБВГД"
    n = len(letters)
    for i, letter in enumerate(letters, start=1):
        print((letter * i).center(n))


def variant_18() -> None:
    """18. Звезда с цифрами — ромбовидное скопление цифр."""
    upper = [1, 3, 5, 7]
    lower = [5, 3, 1]
    width = max(upper + lower)
    for cnt in upper:
        # Цифра по позиции в последовательности 1..len(upper)
        digit = str(upper.index(cnt) + 1)
        print((digit * cnt).center(width))
    for cnt in lower:
        digit = str(len(upper) + lower.index(cnt) + 1)
        print((digit * cnt).center(width))


def variant_19() -> None:
    """19. Ёлочка с символами '*' — 5 ярусов нечётных размеров."""
    n = 5
    for i in range(1, n + 1):
        print(("*" * (2 * i - 1)).center(2 * n - 1))


def variant_20() -> None:
    """20. Ромб с цифрами 1..9 — 9 строк, форма ромба."""
    counts = [1, 3, 5, 7, 9, 7, 5, 3, 1]
    digits = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    width = max(counts)
    for cnt, d in zip(counts, digits):
        print((str(d) * cnt).center(width))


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
