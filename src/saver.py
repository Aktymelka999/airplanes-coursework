import json
import os
from abc import ABC, abstractmethod
from typing import List, Optional

from src.aeroplane import Aeroplane


class AbstractSaver(ABC):
    """Абстрактное хранилище. Потомки: JSON, CSV, БД и т.д."""

    def __init__(self, filepath: str) -> None:
        self._filepath = filepath

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавить самолёт в хранилище."""

    @abstractmethod
    def get_aeroplanes(
        self,
        country: Optional[str] = None,
        min_altitude: Optional[float] = None,
        max_altitude: Optional[float] = None,
    ) -> List[Aeroplane]:
        """Получить самолёты по критериям."""

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удалить самолёт из хранилища."""


class JSONSaver(AbstractSaver):
    """Хранилище самолётов в JSON-файле."""

    def __init__(self, filepath: str = 'aeroplanes.json') -> None:
        super().__init__(filepath)
        self._ensure_file()

    def _ensure_file(self) -> None:
        """Создаёт файл с пустым списком, если его ещё нет."""
        if not os.path.exists(self._filepath):
            with open(self._filepath, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False)

    def _read_all(self) -> List[dict]:
        try:
            with open(self._filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except (json.JSONDecodeError, OSError):
            data = []
        return data if isinstance(data, list) else []

    def _write_all(self, items: List[dict]) -> None:
        with open(self._filepath, 'w', encoding='utf-8') as f:
            json.dump(items, f, ensure_ascii=False, indent=2)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        items = self._read_all()
        record = aeroplane.to_dict()
        if not any(
            item.get('icao24') == record['icao24']
            and item.get('callsign') == record['callsign']
            for item in items
        ):
            items.append(record)
            self._write_all(items)

    def get_aeroplanes(
        self,
        country: Optional[str] = None,
        min_altitude: Optional[float] = None,
        max_altitude: Optional[float] = None,
    ) -> List[Aeroplane]:
        items = self._read_all()
        result = []
        for item in items:
            if country and item.get('country', '').lower() != country.lower():
                continue
            alt = item.get('altitude')
            if min_altitude is not None and (alt is None or alt < min_altitude):
                continue
            if max_altitude is not None and (alt is None or alt > max_altitude):
                continue
            result.append(
                Aeroplane(
                    callsign=item.get('callsign', ''),
                    country=item.get('country', ''),
                    velocity=item.get('velocity'),
                    altitude=alt,
                    icao24=item.get('icao24', ''),
                )
            )
        return result

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        items = self._read_all()
        new_items = [
            item
            for item in items
            if not (
                item.get('icao24') == aeroplane.icao24
                and item.get('callsign') == aeroplane.callsign
            )
        ]
        self._write_all(new_items)
