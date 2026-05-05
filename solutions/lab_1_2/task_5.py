"""Лабораторная работа №1.2, Задание 5 — перевод псевдокода в Python.

Каждый вариант — самодостаточная функция с демонстрационным вводом.
Вместо input() используются константы, чтобы скрипт прогонялся без
интерактивного ввода. При желании любую константу можно заменить на input().
"""

import math
import random
import string
import sys


def variant_01() -> None:
    """1. Сумма двух чисел с проверкой ввода."""
    raw_a, raw_b = "5", "12.7"  # эмуляция input()
    try:
        a, b = float(raw_a), float(raw_b)
    except ValueError:
        print("Ошибка: ожидались числа")
        return
    print(f"Ввод: a={a}, b={b}")
    print(f"СУММА = {a + b}")


def variant_02() -> None:
    """2. Чётность числа с обработкой ошибок ввода."""
    for raw in ("8", "13", "abc"):
        try:
            n = int(raw)
        except ValueError:
            print(f"{raw!r}: не число")
            continue
        print(f"{n}: {'Четное' if n % 2 == 0 else 'Нечетное'}")


def variant_03() -> None:
    """3. Факториал — итеративная и рекурсивная версии."""

    def factorial_iter(n: int) -> int:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

    def factorial_rec(n: int) -> int:
        return 1 if n <= 1 else n * factorial_rec(n - 1)

    n = 6
    print(f"n={n}")
    print(f"  Итеративно: {factorial_iter(n)}")
    print(f"  Рекурсивно: {factorial_rec(n)}")


def variant_04() -> None:
    """4. Максимум из трёх чисел через max()."""
    a, b, c = 14, 27, 9
    print(f"Числа: {a}, {b}, {c}")
    print(f"Максимум: {max(a, b, c)}")


def variant_05() -> None:
    """5. Палиндром — два способа: срезом и явным сравнением."""
    s = "топот"

    def by_slice(text: str) -> bool:
        cleaned = text.lower().replace(" ", "")
        return cleaned == cleaned[::-1]

    def by_loop(text: str) -> bool:
        cleaned = text.lower().replace(" ", "")
        for i in range(len(cleaned) // 2):
            if cleaned[i] != cleaned[-1 - i]:
                return False
        return True

    print(f"Слово: {s!r}")
    print(f"  Срезом:    {'Палиндром' if by_slice(s) else 'Не палиндром'}")
    print(f"  Циклом:    {'Палиндром' if by_loop(s) else 'Не палиндром'}")


def variant_06() -> None:
    """6. Сортировка методом пузырька."""
    arr = [64, 34, 25, 12, 22, 11, 90]
    a = arr.copy()
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    print(f"Исходный:    {arr}")
    print(f"Сортирован.: {a}")


def variant_07() -> None:
    """7. Калькулятор с поддержкой +, -, *, / и обработкой ошибок."""
    def calc(x: float, op: str, y: float) -> float | str:
        if op == "+":
            return x + y
        if op == "-":
            return x - y
        if op == "*":
            return x * y
        if op == "/":
            if y == 0:
                return "Деление на ноль"
            return x / y
        return "Неизвестная операция"

    examples = [(10, "+", 5), (10, "-", 7), (8, "*", 4), (15, "/", 3), (5, "/", 0)]
    for a, op, b in examples:
        print(f"{a} {op} {b} = {calc(a, op, b)}")


def variant_08() -> None:
    """8. Високосный год."""
    for year in (2000, 1900, 2024, 2023):
        leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
        print(f"{year}: {'Високосный' if leap else 'Обычный'}")


def variant_09() -> None:
    """9. FizzBuzz до n с эффективной реализацией (один проход)."""
    n = 20
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    print(" ".join(out))


def variant_10() -> None:
    """10. Простые числа до n методом «Решета Эратосфена» (оптимизированный)."""
    n = 30
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    primes = [i for i, ok in enumerate(sieve) if ok]
    print(f"Простые до {n}: {primes}")


def variant_11() -> None:
    """11. Поиск подстроки и подсчёт её вхождений."""
    text = "Python — это здорово. Python мощный. Python простой."
    sub = "Python"
    if sub in text:
        print(f"{sub!r}: найдено, вхождений: {text.count(sub)}")
    else:
        print("Не найдено")


def variant_12() -> None:
    """12. Таймер с поддержкой паузы (без реального time.sleep — эмуляция)."""
    class Timer:
        def __init__(self) -> None:
            self.elapsed = 0.0
            self.running = False

        def start(self) -> None:
            self.running = True

        def pause(self) -> None:
            self.running = False

        def tick(self, dt: float) -> None:
            if self.running:
                self.elapsed += dt

    t = Timer()
    t.start()
    t.tick(2.5)  # 2.5 секунды работы
    t.pause()
    t.tick(10)   # пауза, не считаем
    t.start()
    t.tick(1.0)
    print(f"Прошло секунд: {t.elapsed}")


def variant_13() -> None:
    """13. Запись/чтение файла с обработкой ошибок (используется временный файл)."""
    import tempfile
    import os

    text = "Тестовая запись\nВторая строка"
    path = os.path.join(tempfile.gettempdir(), "lab_1_2_var_13.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"Содержимое: {content!r}")
    except OSError as e:
        print(f"Ошибка файла: {e}")
    finally:
        try:
            os.remove(path)
        except OSError:
            pass


def variant_14() -> None:
    """14. Матрица вложенными списками — заполнение и вывод."""
    rows, cols = 3, 4
    matrix = [[i * cols + j + 1 for j in range(cols)] for i in range(rows)]
    print(f"Матрица {rows}x{cols}:")
    for row in matrix:
        print("  " + " ".join(f"{v:3d}" for v in row))


def variant_15() -> None:
    """15. Телефонный справочник: добавление, поиск, удаление, изменение."""
    book: dict[str, str] = {}

    def add(name: str, phone: str) -> None:
        book[name] = phone

    def find(name: str) -> str:
        return book.get(name, "не найдено")

    def remove(name: str) -> None:
        book.pop(name, None)

    def update(name: str, phone: str) -> None:
        if name in book:
            book[name] = phone

    add("Иван", "+7-900-100-20-30")
    add("Мария", "+7-911-555-77-99")
    update("Иван", "+7-900-111-22-33")
    print(f"Иван:  {find('Иван')}")
    print(f"Мария: {find('Мария')}")
    remove("Иван")
    print(f"Иван (после удаления): {find('Иван')}")


def variant_16() -> None:
    """16. Генератор паролей с проверкой надёжности."""
    def generate(length: int) -> str:
        pool = string.ascii_letters + string.digits + "!@#$%&*"
        return "".join(random.choice(pool) for _ in range(length))

    def strength(pw: str) -> str:
        has_upper = any(c.isupper() for c in pw)
        has_lower = any(c.islower() for c in pw)
        has_digit = any(c.isdigit() for c in pw)
        has_special = any(c in "!@#$%&*" for c in pw)
        score = sum([has_upper, has_lower, has_digit, has_special, len(pw) >= 12])
        return ["слабый", "слабый", "средний", "хороший", "сильный", "очень сильный"][score]

    random.seed(42)  # детерминированный пример
    pw = generate(12)
    print(f"Пароль: {pw}")
    print(f"Надёжность: {strength(pw)}")


def variant_17() -> None:
    """17. Система оценок: средний балл + распределение по видам."""
    grades = [5, 4, 5, 3, 4]
    avg = sum(grades) / len(grades)
    counts = {g: grades.count(g) for g in (2, 3, 4, 5)}
    if avg >= 4.5:
        verdict = "Отлично"
    elif avg >= 3.5:
        verdict = "Хорошо"
    elif avg >= 2.5:
        verdict = "Удовлетворительно"
    else:
        verdict = "Неудовлетворительно"
    print(f"Оценки: {grades}")
    print(f"Средний балл: {avg:.2f} → {verdict}")
    print(f"Распределение: {counts}")


def variant_18() -> None:
    """18. Календарь месяца с учётом високосного года."""
    import calendar
    year, month = 2024, 2  # февраль високосного года
    cal = calendar.monthcalendar(year, month)
    week_names = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    print(f"{calendar.month_name[month]} {year}")
    print(" ".join(f"{w:>3}" for w in week_names))
    for week in cal:
        print(" ".join(f"{day:>3}" if day else "   " for day in week))


def variant_19() -> None:
    """19. Шифр Цезаря — шифрование и расшифровка."""
    def caesar(text: str, shift: int) -> str:
        result = []
        for ch in text:
            if "а" <= ch <= "я":
                result.append(chr((ord(ch) - ord("а") + shift) % 32 + ord("а")))
            elif "А" <= ch <= "Я":
                result.append(chr((ord(ch) - ord("А") + shift) % 32 + ord("А")))
            elif ch.isalpha():
                base = ord("a") if ch.islower() else ord("A")
                result.append(chr((ord(ch) - base + shift) % 26 + base))
            else:
                result.append(ch)
        return "".join(result)

    plain = "Привет, Hello!"
    encoded = caesar(plain, 3)
    decoded = caesar(encoded, -3)
    print(f"Открытый:  {plain}")
    print(f"Шифр (+3): {encoded}")
    print(f"Расшифр.:  {decoded}")


def variant_20() -> None:
    """20. Учёт товаров с расчётом общей стоимости."""
    goods: list[dict] = []

    def add(name: str, price: float, qty: int) -> None:
        goods.append({"name": name, "price": price, "qty": qty})

    add("Хлеб", 50, 2)
    add("Молоко", 80, 3)
    add("Сыр", 450, 1)
    total = sum(g["price"] * g["qty"] for g in goods)
    print("Товары:")
    for g in goods:
        print(f"  {g['name']:<10} {g['price']:>6.2f} x {g['qty']} = {g['price'] * g['qty']:.2f}")
    print(f"Общая стоимость: {total:.2f}")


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
