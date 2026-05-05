"""Лабораторная работа №1, Задание 3 — вычисление числовых характеристик.

Чтобы скрипт запускался без ввода пользователем (для проверки), у каждого
варианта есть демонстрационные данные. Реальный ввод можно вернуть, заменив
константы на input() в начале функции.
"""

import math
import sys


def variant_01() -> None:
    """1. Сумма и разность квадратов двух чисел + среднее арифметическое квадратов."""
    a, b = 4, 7  # пример ввода
    sq_a, sq_b = a * a, b * b
    print(f"Числа: a={a}, b={b}")
    print(f"Сумма квадратов:    {sq_a + sq_b}")
    print(f"Разность квадратов: {sq_a - sq_b}")
    print(f"Среднее ариф. кв.:  {(sq_a + sq_b) / 2}")


def variant_02() -> None:
    """2. Площадь, периметр и средняя длина стороны прямоугольника."""
    length, width = 8.0, 5.0
    area = length * width
    perim = 2 * (length + width)
    avg_side = (length + width) / 2
    print(f"Стороны: {length} x {width}")
    print(f"Площадь:           {area}")
    print(f"Периметр:          {perim}")
    print(f"Средняя сторона:   {avg_side}")


def variant_03() -> None:
    """3. Сумма, произведение и среднее арифметическое трёх дробей."""
    from fractions import Fraction
    fracs = [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)]
    s = sum(fracs)
    p = math.prod(fracs)
    avg = s / 3
    print(f"Дроби: {[str(f) for f in fracs]}")
    print(f"Сумма:                {s} ≈ {float(s):.4f}")
    print(f"Произведение:         {p} ≈ {float(p):.4f}")
    print(f"Среднее арифмет.:     {avg} ≈ {float(avg):.4f}")


def variant_04() -> None:
    """4. Объём, площадь поверхности и среднее ребро параллелепипеда."""
    a, b, c = 3.0, 4.0, 5.0
    volume = a * b * c
    surface = 2 * (a * b + b * c + a * c)
    avg_edge = (a + b + c) / 3
    print(f"Стороны: {a}, {b}, {c}")
    print(f"Объём:              {volume}")
    print(f"Площадь поверхн.:   {surface}")
    print(f"Среднее ребро:      {avg_edge:.4f}")


def variant_05() -> None:
    """5. Среднее, максимум и минимум трёх температур."""
    temps = [20.5, 23.1, 18.7]
    print(f"Температуры: {temps}")
    print(f"Среднее:  {sum(temps) / len(temps):.2f}")
    print(f"Максимум: {max(temps)}")
    print(f"Минимум:  {min(temps)}")


def variant_06() -> None:
    """6. Перевод трёх скоростей из км/ч в м/с и средняя скорость."""
    speeds_kmh = [60, 90, 72]
    speeds_ms = [v / 3.6 for v in speeds_kmh]
    avg_kmh = sum(speeds_kmh) / len(speeds_kmh)
    print(f"Скорости (км/ч): {speeds_kmh}")
    print(f"Скорости (м/с):  {[round(v, 2) for v in speeds_ms]}")
    print(f"Средняя (км/ч):  {avg_kmh:.2f}")
    print(f"Средняя (м/с):   {avg_kmh / 3.6:.2f}")


def variant_07() -> None:
    """7. Общее, среднее расстояние и сумма квадратов трёх расстояний."""
    distances = [120.0, 75.5, 200.0]
    total = sum(distances)
    avg = total / len(distances)
    sq_sum = sum(d ** 2 for d in distances)
    print(f"Расстояния (м): {distances}")
    print(f"Общее:          {total}")
    print(f"Среднее:        {avg:.2f}")
    print(f"Сумма квадрат.: {sq_sum}")


def variant_08() -> None:
    """8. Общее, среднее время и сумма квадратов трёх временных интервалов."""
    hours = [1.5, 2.25, 3.0]
    total_min = sum(h * 60 for h in hours)
    avg_min = total_min / len(hours)
    sq_sum = sum(h ** 2 for h in hours)
    print(f"Время (часы):       {hours}")
    print(f"Общее (минуты):     {total_min}")
    print(f"Среднее (минуты):   {avg_min:.2f}")
    print(f"Сумма квадратов ч.: {sq_sum}")


def variant_09() -> None:
    """9. Средний балл, максимум и минимум трёх оценок."""
    grades = [4, 5, 3]
    print(f"Оценки: {grades}")
    print(f"Средний балл: {sum(grades) / len(grades):.2f}")
    print(f"Максимум:     {max(grades)}")
    print(f"Минимум:      {min(grades)}")


def variant_10() -> None:
    """10. Общая стоимость, средняя цена и сумма квадратов трёх цен."""
    prices = [199.99, 250.50, 175.0]
    total = sum(prices)
    avg = total / len(prices)
    sq_sum = sum(p ** 2 for p in prices)
    print(f"Цены: {prices}")
    print(f"Общая стоимость: {total:.2f}")
    print(f"Средняя цена:    {avg:.2f}")
    print(f"Сумма квадратов: {sq_sum:.2f}")


def variant_11() -> None:
    """11. Сумма длин окружностей, средняя длина и сумма площадей трёх окружностей."""
    radii = [3.0, 5.0, 7.0]
    circs = [2 * math.pi * r for r in radii]
    areas = [math.pi * r ** 2 for r in radii]
    print(f"Радиусы: {radii}")
    print(f"Длины окружностей: {[round(c, 2) for c in circs]}")
    print(f"Сумма длин:        {sum(circs):.2f}")
    print(f"Средняя длина:     {sum(circs) / 3:.2f}")
    print(f"Сумма площадей:    {sum(areas):.2f}")


def variant_12() -> None:
    """12. Проверка суммы, средний угол и сумма квадратов трёх углов треугольника."""
    angles = [60.0, 80.0, 40.0]
    total = sum(angles)
    print(f"Углы: {angles}")
    print(f"Сумма:           {total}", "(валидно)" if math.isclose(total, 180) else "(НЕ валидно — не треугольник!)")
    print(f"Средний угол:    {total / 3:.2f}")
    print(f"Сумма квадратов: {sum(a ** 2 for a in angles)}")


def variant_13() -> None:
    """13. Общая, средняя масса и сумма квадратов трёх масс."""
    masses = [12.5, 8.0, 15.5]
    total = sum(masses)
    avg = total / len(masses)
    sq_sum = sum(m ** 2 for m in masses)
    print(f"Массы (кг): {masses}")
    print(f"Общая масса:     {total}")
    print(f"Средняя масса:   {avg:.2f}")
    print(f"Сумма квадратов: {sq_sum}")


def variant_14() -> None:
    """14. Среднее, максимум и минимум трёх скоростей ветра."""
    wind = [5.0, 12.5, 7.8]
    print(f"Скорости ветра (м/с): {wind}")
    print(f"Средняя:  {sum(wind) / len(wind):.2f}")
    print(f"Максимум: {max(wind)}")
    print(f"Минимум:  {min(wind)}")


def variant_15() -> None:
    """15. Общий, средний объём и сумма кубов трёх объёмов."""
    volumes = [2.5, 4.0, 1.5]
    total = sum(volumes)
    avg = total / len(volumes)
    cube_sum = sum(v ** 3 for v in volumes)
    print(f"Объёмы (л): {volumes}")
    print(f"Общий объём:  {total}")
    print(f"Средний:      {avg:.2f}")
    print(f"Сумма кубов:  {cube_sum:.4f}")


def variant_16() -> None:
    """16. Общая, средняя площадь и сумма квадратов трёх площадей."""
    areas = [10.5, 25.0, 18.5]
    total = sum(areas)
    avg = total / len(areas)
    sq_sum = sum(a ** 2 for a in areas)
    print(f"Площади: {areas}")
    print(f"Общая:           {total}")
    print(f"Средняя:         {avg:.2f}")
    print(f"Сумма квадратов: {sq_sum}")


def variant_17() -> None:
    """17. Среднее, максимум и минимум трёх высот."""
    heights = [123.5, 87.0, 156.2]
    print(f"Высоты (м): {heights}")
    print(f"Средняя:  {sum(heights) / len(heights):.2f}")
    print(f"Максимум: {max(heights)}")
    print(f"Минимум:  {min(heights)}")


def variant_18() -> None:
    """18. Общий, средний вес и сумма квадратов трёх весов."""
    weights = [250, 480, 175]
    total = sum(weights)
    avg = total / len(weights)
    sq_sum = sum(w ** 2 for w in weights)
    print(f"Веса (г): {weights}")
    print(f"Общий вес:       {total}")
    print(f"Средний вес:     {avg:.2f}")
    print(f"Сумма квадратов: {sq_sum}")


def variant_19() -> None:
    """19. Среднее, максимум и минимум трёх скоростей роста."""
    growths = [12.5, 8.0, 15.5]
    print(f"Скорости роста (см/год): {growths}")
    print(f"Средняя:  {sum(growths) / len(growths):.2f}")
    print(f"Максимум: {max(growths)}")
    print(f"Минимум:  {min(growths)}")


def variant_20() -> None:
    """20. Среднее, максимум и минимум трёх концентраций."""
    concentrations = [25.0, 47.5, 33.2]
    print(f"Концентрации (%): {concentrations}")
    print(f"Средняя:  {sum(concentrations) / len(concentrations):.2f}")
    print(f"Максимум: {max(concentrations)}")
    print(f"Минимум:  {min(concentrations)}")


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
