"""Лабораторная работа №1, Задание 4 — обработка числовых последовательностей.

Все варианты сводятся к одному паттерну: посчитать среднее значение
последовательности и количество элементов, удовлетворяющих условию
относительно порога. Поэтому используется общая функция analyze_series,
а каждый вариант лишь задаёт свои данные, единицы измерения и условие.
"""

import sys
from typing import Callable


def analyze_series(
    series: list[float],
    label: str,
    units: str,
    condition: Callable[[float, float], bool],
    threshold: float,
    threshold_label: str,
) -> None:
    avg = sum(series) / len(series)
    count = sum(1 for v in series if condition(v, threshold))
    print(f"{label}: {series} ({units})")
    print(f"  Среднее значение: {avg:.2f} {units}")
    print(f"  Количество элементов {threshold_label}: {count}")


def gt(v: float, t: float) -> bool:
    return v > t


def lt(v: float, t: float) -> bool:
    return v < t


def variant_01() -> None:
    """1. Анализ осадков: средняя норма за месяц + дни с осадками > 5 мм."""
    rain = [0, 2.5, 8, 0, 0, 12, 4, 6, 0, 0, 3, 9, 1, 0, 0, 7, 5.5, 0, 11, 0,
            2, 0, 0, 8, 0, 0, 4.5, 6, 0, 3]
    analyze_series(rain, "Осадки за месяц", "мм", gt, 5, "> 5 мм")


def variant_02() -> None:
    """2. Контроль веса: средний вес и дни, когда вес был ниже 70 кг."""
    weights = [72.5, 71.0, 69.8, 70.2, 68.9, 71.5, 72.0]
    analyze_series(weights, "Вес за неделю", "кг", lt, 70, "< 70 кг")


def variant_03() -> None:
    """3. Анализ успеваемости: средний балл и оценки выше 85."""
    scores = [78, 92, 85, 88, 76, 95, 81, 90, 70, 87]
    analyze_series(scores, "Оценки", "баллов", gt, 85, "> 85 баллов")


def variant_04() -> None:
    """4. Контроль температуры оборудования: средняя и измерения выше нормы 75°C."""
    temps = [70, 73, 78, 72, 80, 76, 71, 74, 79, 75]
    analyze_series(temps, "Температура оборудования", "°C", gt, 75, "> 75°C")


def variant_05() -> None:
    """5. Анализ продаж: среднее за неделю и дни с продажами выше среднего."""
    sales = [1200, 1350, 980, 1500, 1100, 1450, 1250]
    avg = sum(sales) / len(sales)
    above = sum(1 for s in sales if s > avg)
    print(f"Продажи: {sales} (тыс. руб.)")
    print(f"  Средний объём: {avg:.2f} тыс. руб.")
    print(f"  Дней с продажами выше среднего: {above}")


def variant_06() -> None:
    """6. Контроль энергопотребления: средний расход и дни > 100 кВт."""
    energy = [85, 110, 95, 120, 88, 105, 92]
    analyze_series(energy, "Расход энергии", "кВт", gt, 100, "> 100 кВт")


def variant_07() -> None:
    """7. Посещаемость сайта: среднее посетителей и дни выше среднего."""
    visitors = [320, 280, 410, 350, 290, 380, 330]
    avg = sum(visitors) / len(visitors)
    above = sum(1 for v in visitors if v > avg)
    print(f"Посетители: {visitors}")
    print(f"  Среднее: {avg:.2f}")
    print(f"  Дней выше среднего: {above}")


def variant_08() -> None:
    """8. Контроль давления: среднее и измерения выше нормы 130."""
    pressure = [120, 135, 128, 140, 125, 132, 122]
    analyze_series(pressure, "Давление", "мм рт. ст.", gt, 130, "> 130")


def variant_09() -> None:
    """9. Влажность воздуха: среднее и измерения ниже 40%."""
    humidity = [45, 38, 42, 35, 50, 39, 47, 36]
    analyze_series(humidity, "Влажность", "%", lt, 40, "< 40%")


def variant_10() -> None:
    """10. Скорость ветра: средняя и измерения > 15 м/с."""
    wind = [10, 18, 12, 20, 8, 16, 14]
    analyze_series(wind, "Скорость ветра", "м/с", gt, 15, "> 15 м/с")


def variant_11() -> None:
    """11. Цены на товар: средняя цена и дни с ценой выше рыночной (=среднее)."""
    prices = [99, 102, 95, 110, 98, 105, 100]
    market = sum(prices) / len(prices)
    above = sum(1 for p in prices if p > market)
    print(f"Цены: {prices} (руб.)")
    print(f"  Средняя/рыночная: {market:.2f} руб.")
    print(f"  Дней выше рыночной: {above}")


def variant_12() -> None:
    """12. Уровень шума: средний и измерения выше допустимого 60 дБ."""
    noise = [55, 65, 58, 70, 52, 62, 59]
    analyze_series(noise, "Шум", "дБ", gt, 60, "> 60 дБ")


def variant_13() -> None:
    """13. Температура процессора: средняя и измерения выше критического 85°C."""
    cpu = [70, 82, 88, 75, 90, 80, 95]
    analyze_series(cpu, "Температура CPU", "°C", gt, 85, "> 85°C")


def variant_14() -> None:
    """14. Уровень заряда батареи: средний и измерения ниже 20%."""
    battery = [85, 60, 18, 45, 12, 30, 22, 8]
    analyze_series(battery, "Заряд батареи", "%", lt, 20, "< 20%")


def variant_15() -> None:
    """15. Время работы оборудования: среднее и смены с превышением нормы 8 часов."""
    hours = [8.5, 7.0, 9.0, 8.0, 10.5, 7.5, 8.2]
    analyze_series(hours, "Время работы", "часов", gt, 8, "> 8 часов")


def variant_16() -> None:
    """16. Уровень жидкости: средний и измерения ниже минимального 30."""
    levels = [45, 25, 50, 28, 35, 60, 22]
    analyze_series(levels, "Уровень жидкости", "%", lt, 30, "< 30")


def variant_17() -> None:
    """17. Энергопотребление: среднее и дни с расходом выше нормы 1000 кВт·ч."""
    energy = [950, 1100, 980, 1200, 920, 1050, 990]
    analyze_series(energy, "Энергопотребление", "кВт·ч", gt, 1000, "> 1000 кВт·ч")


def variant_18() -> None:
    """18. Уровень загрязнения воздуха: средний и измерения выше нормы 50 PM2.5."""
    pollution = [40, 55, 45, 60, 35, 52, 48]
    analyze_series(pollution, "Загрязнение", "PM2.5", gt, 50, "> 50 PM2.5")


def variant_19() -> None:
    """19. Температура хранения: средняя и измерения вне диапазона [2, 8]°C."""
    storage = [3.5, 4.0, 9.0, 1.5, 5.0, 7.5, 8.5, 2.5]
    avg = sum(storage) / len(storage)
    out_of_range = sum(1 for t in storage if t < 2 or t > 8)
    print(f"Температура хранения: {storage} °C")
    print(f"  Средняя: {avg:.2f} °C")
    print(f"  Вне диапазона [2, 8]: {out_of_range}")


def variant_20() -> None:
    """20. Уровень освещенности: средний и измерения ниже нормы 300 лк."""
    light = [350, 280, 320, 250, 400, 295, 330]
    analyze_series(light, "Освещенность", "лк", lt, 300, "< 300 лк")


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
