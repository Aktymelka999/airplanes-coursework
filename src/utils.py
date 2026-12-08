from typing import List

from src.aeroplane import Aeroplane


def filter_by_country(planes: List[Aeroplane], countries: List[str]) -> List[Aeroplane]:
    """Оставляет самолёты, зарегистрированные в одной из перечисленных стран."""
    if not countries:
        return list(planes)
    wanted = {c.lower() for c in countries}
    return [p for p in planes if p.country.lower() in wanted]


def filter_by_altitude_range(
    planes: List[Aeroplane], altitude_range: str
) -> List[Aeroplane]:
    """Оставляет самолёты в диапазоне высот. Пример ввода: 1000 - 15000"""
    try:
        left, right = altitude_range.split('-')
        min_alt, max_alt = float(left), float(right)
        if min_alt > max_alt:
            min_alt, max_alt = max_alt, min_alt
    except (ValueError, AttributeError):
        raise ValueError('Диапазон высот вводите в формате: 1000 - 15000')
    return [
        p for p in planes
        if p.altitude is not None and min_alt <= p.altitude <= max_alt
    ]


def get_top(planes: List[Aeroplane], top_n: int) -> List[Aeroplane]:
    """Топ N самолётов по высоте, сортировка DESC."""
    if top_n <= 0:
        raise ValueError('Число N должно быть положительным')
    return sorted(planes, reverse=True)[:top_n]


def print_planes(planes: List[Aeroplane], header: str = 'Результаты:') -> None:
    print(header)
    if not planes:
        print('  (ничего не найдено)')
    for i, p in enumerate(planes, start=1):
        print(f'  {i}. {p}')
