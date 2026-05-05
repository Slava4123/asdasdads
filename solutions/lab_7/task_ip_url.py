"""Лабораторная работа №7 — задачи на IP-адреса и URL.

Решает оба примера из методички и оба задания "РЕШИТЬ ЗАДАНИЯ":
- собирает IP-адрес из обрывков, гарантируя что каждый октет в [0, 255]
- собирает URL по фрагментам в правильном порядке (протокол://сервер/файл).
"""

from itertools import permutations


def assemble_ip(fragments: dict[str, str]) -> tuple[str, str] | None:
    """Перебирает перестановки фрагментов и находит ту, где IP корректен.

    Корректный IP: 4 октета [0, 255], разделены точками, без ведущих нулей
    у многозначных чисел. Возвращает (последовательность букв, сам IP) или None.
    """
    keys = list(fragments)
    for perm in permutations(keys):
        candidate = "".join(fragments[k] for k in perm)
        parts = candidate.split(".")
        if len(parts) != 4:
            continue
        if all(p.isdigit() and 0 <= int(p) <= 255 and (p == "0" or not p.startswith("0")) for p in parts):
            return "".join(perm), candidate
    return None


def assemble_url(
    fragments: dict[str, str],
    *,
    protocol: str,
    server: str,
    filename: str,
) -> tuple[str, str] | None:
    """Собирает URL вида <протокол>://<сервер>/<файл> из фрагментов.

    Возвращает (последовательность букв, итоговый URL).
    """
    target = f"{protocol}://{server}/{filename}"
    keys = list(fragments)
    for r in range(1, len(keys) + 1):
        for perm in permutations(keys, r):
            candidate = "".join(fragments[k] for k in perm)
            if candidate == target:
                return "".join(perm), candidate
    return None


def example_ip_a() -> None:
    """Пример из методички: фрагменты А, Б, В, Г → IP 20.3.13.643 не подходит, искать корректный."""
    print("--- Пример 1 (методичка) ---")
    fragments = {"А": "643", "Б": "13", "В": ".13", "Г": "20"}
    # В методичке ответ ГБВА, проверим:
    result = assemble_ip(fragments)
    if result:
        order, ip = result
        print(f"Порядок: {order}, IP: {ip}")
    else:
        print("Не удалось собрать корректный IP")


def example_url() -> None:
    """Пример URL: ftp://com.edu/htm.net (ответ ЖГБВАЕД)."""
    print("--- Пример URL (методичка) ---")
    fragments = {
        "А": "/", "Б": "com", "В": ".edu", "Г": "://",
        "Д": ".net", "Е": "htm", "Ж": "ftp",
    }
    result = assemble_url(
        fragments, protocol="ftp", server="com.edu", filename="htm.net",
    )
    if result:
        order, url = result
        print(f"Порядок: {order}, URL: {url}")
    else:
        print("Не удалось собрать URL")


def task_1_misha_ip() -> None:
    """Задание 1: фрагменты Миши А=17, Б=.44, В=4.144, Г=9.13 → IP."""
    print("--- Задание 1 (Миша) ---")
    fragments = {"А": "17", "Б": ".44", "В": "4.144", "Г": "9.13"}
    result = assemble_ip(fragments)
    if result:
        order, ip = result
        print(f"Порядок: {order}, IP: {ip}")
    else:
        print("Не удалось собрать корректный IP")


def task_2_school_url() -> None:
    """Задание 2: ftp://school.org/test.xls по фрагментам 1..7."""
    print("--- Задание 2 (school.org) ---")
    fragments = {
        "1": "test", "2": "school", "3": "/", "4": "://",
        "5": ".org", "6": ".xls", "7": "ftp",
    }
    result = assemble_url(
        fragments, protocol="ftp", server="school.org", filename="test.xls",
    )
    if result:
        order, url = result
        print(f"Порядок: {order}, URL: {url}")
    else:
        print("Не удалось собрать URL")


if __name__ == "__main__":
    example_ip_a()
    print()
    example_url()
    print()
    task_1_misha_ip()
    print()
    task_2_school_url()
