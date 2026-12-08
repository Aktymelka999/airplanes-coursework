from typing import Optional


class Aeroplane:
    """Самолёт с валидацией атрибутов и сравнением по скорости и высоте."""

    def __init__(
        self,
        callsign: str,
        country: str,
        velocity: Optional[float],
        altitude: Optional[float],
        icao24: str = '',
    ) -> None:
        self.icao24 = icao24          # бортовой номер (transponder)
        self.callsign = callsign      # позывной
        self.country = country        # страна регистрации
        self.velocity = velocity      # скорость, м/с
        self.altitude = altitude      # высота, м (может быть отрицательной — на земле)

    @property
    def icao24(self) -> str:
        return self._icao24

    @icao24.setter
    def icao24(self, value) -> None:
        if value is None:
            value = ''
        if not isinstance(value, str):
            raise ValueError('Бортовой номер должен быть строкой')
        self._icao24 = value.strip()

    @property
    def callsign(self) -> str:
        return self._callsign

    @callsign.setter
    def callsign(self, value) -> None:
        if value is None:
            value = ''
        if not isinstance(value, str):
            raise ValueError('Позывной должен быть строкой')
        self._callsign = value.strip()

    @property
    def country(self) -> str:
        return self._country

    @country.setter
    def country(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError('Страна должна быть непустой строкой')
        self._country = value.strip()

    @property
    def velocity(self) -> Optional[float]:
        return self._velocity

    @velocity.setter
    def velocity(self, value) -> None:
        self._velocity = self._validate_number(value, 'Скорость', allow_negative=False)

    @property
    def altitude(self) -> Optional[float]:
        return self._altitude

    @altitude.setter
    def altitude(self, value) -> None:
        self._altitude = self._validate_number(value, 'Высота', allow_negative=True)

    @staticmethod
    def _validate_number(value, name: str, allow_negative: bool = False) -> Optional[float]:
        """Проверка числового поля. None — допустимо (OpenSky не всегда отдаёт данные)."""
        if value is None:
            return None
        try:
            num = float(value)
        except (TypeError, ValueError):
            raise ValueError(f'{name} должна быть числом или None')
        if not allow_negative and num < 0:
            raise ValueError(f'{name} не может быть отрицательной')
        return num

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.callsign == other.callsign and self.icao24 == other.icao24

    def __lt__(self, other: 'Aeroplane') -> bool:
        return self._compare('altitude', other)

    def __hash__(self) -> int:
        return hash((self.callsign, self.icao24))

    def _compare(self, attr: str, other: 'Aeroplane') -> bool:
        """Сравнение с учётом None: самолёт без данных всегда «ниже»."""
        my = getattr(self, attr)
        their = getattr(other, attr)
        if my is None:
            return their is not None
        if their is None:
            return False
        return my < their

    def by_velocity(self, other: 'Aeroplane') -> bool:
        """True, если этот самолёт медленнее второго."""
        return self._compare('velocity', other)

    def __str__(self) -> str:
        vel = f'{self.velocity:.1f} м/с' if self.velocity is not None else 'нет данных'
        alt = f'{self.altitude:.0f} м' if self.altitude is not None else 'нет данных'
        return f'{self.callsign or self.icao24} ({self.country}): {vel}, высота {alt}'

    def __repr__(self) -> str:
        return self.__str__()

    def to_dict(self) -> dict:
        """Для сохранения в JSON."""
        return {
            'icao24': self.icao24,
            'callsign': self.callsign,
            'country': self.country,
            'velocity': self.velocity,
            'altitude': self.altitude,
        }

    @classmethod
    def cast_to_object_list(cls, opensky_response: dict) -> list:
        """Превращает ответ OpenSky в список объектов Aeroplane."""
        result: list = []
        if not opensky_response or not opensky_response.get('states'):
            return result
        for state in opensky_response['states']:
            if len(state) < 14:
                continue
            result.append(
                cls(
                    icao24=state[0],
                    callsign=state[1] or '',
                    country=state[2],
                    velocity=state[9],
                    altitude=state[13] or state[7],
                )
            )
        return result
