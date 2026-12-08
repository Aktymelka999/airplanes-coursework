import pytest

from src.aeroplane import Aeroplane


def test_icao24_none_allowed():
    assert Aeroplane('X', 'Spain', None, None, icao24=None).icao24 == ''


def test_icao24_wrong_type():
    with pytest.raises(ValueError):
        Aeroplane('X', 'Spain', None, None, icao24=123)


def test_callsign_none_allowed():
    assert Aeroplane(None, 'Spain', None, None).callsign == ''


def test_callsign_wrong_type():
    with pytest.raises(ValueError):
        Aeroplane(123, 'Spain', None, None)


def test_velocity_wrong_type():
    with pytest.raises(ValueError):
        Aeroplane('X', 'Spain', 'быстро', None)


def test_altitude_wrong_type():
    with pytest.raises(ValueError):
        Aeroplane('X', 'Spain', None, 'высоко')


def test_compare_with_none():
    a = Aeroplane('A', 'Spain', None, None)
    b = Aeroplane('B', 'Spain', 100.0, 1000.0)
    assert a < b and not b < a
    assert b.by_velocity(a) is False


def test_eq_with_other_class():
    assert Aeroplane('A', 'Spain', None, None) != 'не самолёт'


def test_str_with_none():
    s = str(Aeroplane('A', 'Spain', None, None))
    assert 'нет данных' in s


def test_cast_to_object_list_bad_response():
    assert Aeroplane.cast_to_object_list(None) == []
    assert Aeroplane.cast_to_object_list({}) == []
    assert Aeroplane.cast_to_object_list({'states': None}) == []
    short = {'states': [['abc', 'CALL', 'Spain', 1.0]]}
    assert Aeroplane.cast_to_object_list(short) == []
