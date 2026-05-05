"""Лабораторная работа №7, Задание 2 — определение IP-адресов сайтов.

Использует стандартный модуль socket для разрешения доменного имени
в IP-адрес (то же, что делает команда nslookup).
"""

import socket


SITES = [
    "www.lenta.ru",
    "www.google.ru",
    "www.yale.edu",
    "shkolaedu.ru",
    "spb.edu",
]


def resolve(host: str) -> str:
    try:
        return socket.gethostbyname(host)
    except socket.gaierror as e:
        return f"не разрешено ({e.strerror or e})"


def main() -> None:
    print(f"{'Сайт':<20} {'IP-адрес'}")
    print("-" * 50)
    for site in SITES:
        print(f"{site:<20} {resolve(site)}")


if __name__ == "__main__":
    main()
