"""Лабораторная работа №8 — задачи на маски подсети.

Утилита разбирает IP-адреса и маски, считает адрес сети через
поразрядное И, восстанавливает маску по адресу узла и адресу сети.
Решает все 4 задачи из методички.
"""


def ip_to_int(ip: str) -> int:
    """IP-адрес 'A.B.C.D' → 32-битное целое."""
    parts = [int(p) for p in ip.split(".")]
    if len(parts) != 4 or any(not 0 <= p <= 255 for p in parts):
        raise ValueError(f"Некорректный IP: {ip!r}")
    return (parts[0] << 24) | (parts[1] << 16) | (parts[2] << 8) | parts[3]


def int_to_ip(value: int) -> str:
    """32-битное целое → строка IP."""
    return ".".join(str((value >> shift) & 0xFF) for shift in (24, 16, 8, 0))


def network_address(ip: str, mask: str) -> str:
    """Адрес сети = IP И маска (поразрядное И)."""
    return int_to_ip(ip_to_int(ip) & ip_to_int(mask))


# Допустимые значения октета маски — только contiguous-биты слева:
# 11111111=255, 11111110=254, ..., 10000000=128, 00000000=0
VALID_MASK_OCTETS = [0, 128, 192, 224, 240, 248, 252, 254, 255]


def find_third_octet_of_mask(ip: str, network: str) -> int:
    """Подобрать третий октет маски, чтобы IP И маска == адрес сети.

    Маска контигуальная: первые два октета 255, четвёртый 0
    (стандарт для задач этого типа). Перебираем только валидные значения
    третьего октета — те, у которых единичные биты идут слева непрерывно.
    """
    target = ip_to_int(network)
    for octet in VALID_MASK_OCTETS:
        mask = f"255.255.{octet}.0"
        if ip_to_int(ip) & ip_to_int(mask) == target:
            return octet
    raise ValueError("Подходящая контигуальная маска не найдена")


def task_1() -> None:
    """1. IP=217.9.142.131, маска=255.255.192.0 → адрес сети."""
    ip, mask = "217.9.142.131", "255.255.192.0"
    net = network_address(ip, mask)
    print(f"Задача 1: IP={ip}, маска={mask}")
    print(f"  Адрес сети: {net}")


def task_2() -> None:
    """2. IP=194.128.208.64, маска=255.255.224.0 → адрес сети."""
    ip, mask = "194.128.208.64", "255.255.224.0"
    net = network_address(ip, mask)
    print(f"Задача 2: IP={ip}, маска={mask}")
    print(f"  Адрес сети: {net}")


def task_3() -> None:
    """3. IP=115.181.92.48, адрес сети=115.181.80.0 → третий октет маски."""
    ip, net = "115.181.92.48", "115.181.80.0"
    octet = find_third_octet_of_mask(ip, net)
    print(f"Задача 3: IP={ip}, адрес сети={net}")
    print(f"  Третий октет маски: {octet}")
    print(f"  Полная маска: 255.255.{octet}.0")


def task_4() -> None:
    """4. IP=111.81.208.27, адрес сети=111.81.192.0 → третий октет маски."""
    ip, net = "111.81.208.27", "111.81.192.0"
    octet = find_third_octet_of_mask(ip, net)
    print(f"Задача 4: IP={ip}, адрес сети={net}")
    print(f"  Третий октет маски: {octet}")
    print(f"  Полная маска: 255.255.{octet}.0")


if __name__ == "__main__":
    for fn in (task_1, task_2, task_3, task_4):
        fn()
        print()
