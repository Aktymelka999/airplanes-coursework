from src.api import NominatimAPI, OpenSkyAPI
from src.aeroplane import Aeroplane
from src.saver import JSONSaver
from src.utils import (
    filter_by_altitude_range,
    filter_by_country,
    get_top,
    print_planes,
)


def fetch_planes(country_name: str) -> list:
    """Получает самолёты в воздушном пространстве страны."""
    nominatim = NominatimAPI()
    country_info = nominatim.get_data(country_name)
    if not country_info:
        print(f"Страна «{country_name}» не найдена, попробуйте другое название")
        return []
    opensky = OpenSkyAPI()
    states = opensky.get_data(bbox=country_info["bbox"])
    return Aeroplane.cast_to_object_list(states)


def user_interaction() -> None:
    saver = JSONSaver("aeroplanes.json")
    aeroplanes = []

    while True:
        print("\n=== Меню ===")
        print("1 — загрузить самолёты по стране")
        print("2 — топ N по высоте полёта")
        print("3 — фильтр по стране регистрации")
        print("4 — фильтр по диапазону высот")
        print("5 — сохранить все загруженные самолёты в JSON")
        print("0 — выход")
        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            country = input("Введите название страны (на английском): ").strip()
            aeroplanes = fetch_planes(country)
            print(f"Загружено самолётов: {len(aeroplanes)}")
        elif choice == "2":
            try:
                top_n = int(input("Сколько самолётов показать в топе? "))
                print_planes(get_top(aeroplanes, top_n), f"Топ {top_n} по высоте:")
            except ValueError as e:
                print(f"Ошибка ввода: {e}")
        elif choice == "3":
            words = input("Страны регистрации через пробел: ").split()
            found = filter_by_country(aeroplanes, words)
            print_planes(found, f"Самолёты из {', '.join(words) or '(все)'}:")
        elif choice == "4":
            try:
                alt_range = input("Введите диапазон высот (пример: 1000 - 15000): ")
                found = filter_by_altitude_range(aeroplanes, alt_range)
                print_planes(found, "Самолёты в заданном диапазоне высот:")
            except ValueError as e:
                print(f"Ошибка ввода: {e}")
        elif choice == "5":
            for p in aeroplanes:
                saver.add_aeroplane(p)
            print(f"Сохранено в файл: {len(aeroplanes)} самолётов")
        elif choice == "0":
            print("Пока! Хорошего полёта ✈")
            break
        else:
            print("Нет такого пункта меню, попробуйте снова")


if __name__ == "__main__":
    user_interaction()