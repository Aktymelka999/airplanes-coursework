# Анализ воздушного движения по данным OpenSky

Курсовая работа: получение данных о самолётах в воздушном пространстве страны
через OpenSky Network и Nominatim, обработка (топ по высоте, фильтры),
сохранение в JSON с валидацией данных.

## Структура
- `src/api.py` — классы API (Nominatim, OpenSky), наследуются от AbstractAPI
- `src/aeroplane.py` — класс Aeroplane: инкапсуляция, валидация, сравнение
- `src/saver.py` — абстрактное хранилище + реализация JSON
- `src/utils.py` — фильтры и топ N
- `main.py` — интерактивное меню
- `tests/` — pytest, покрытие 94%

## Запуск
python main.py

## Тесты
pytest --cov=src --cov-report=term-missing