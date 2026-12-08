import pytest

from src.aeroplane import Aeroplane
from src.utils import filter_by_altitude_range, filter_by_country, get_top


def make_plane(callsign, country, velocity, altitude):
    return Aeroplane(callsign, country, velocity, altitude)


PLANES = [
    make_plane('AAA111', 'Spain', 200.0, 10000.0),
    make_plane('BBB222', 'Portugal', 150.0, 5000.0),
    make_plane('CCC333', 'Morocco', None, None),
    make_plane('DDD444', 'spain', 100.0, -1.0),
]


def test_get_top_desc():
    top = get_top(PLANES, 2)
    assert [p.callsign for p in top] == ['AAA111', 'BBB222']


def test_get_top_invalid_n():
    with pytest.raises(ValueError):
        get_top(PLANES, 0)


def test_filter_by_country_case_insensitive():
    result = filter_by_country(PLANES, ['SPAIN'])
    assert [p.callsign for p in result] == ['AAA111', 'DDD444']


def test_filter_by_country_empty_is_all():
    assert filter_by_country(PLANES, []) == PLANES


def test_filter_by_altitude_range():
    result = filter_by_altitude_range(PLANES, '4000 - 11000')
    assert [p.callsign for p in result] == ['AAA111', 'BBB222']


def test_filter_by_altitude_wrong_format():
    with pytest.raises(ValueError):
        filter_by_altitude_range(PLANES, '2000')


def test_aeroplane_invalid_velocity():
    with pytest.raises(ValueError):
        make_plane('XXX', 'Spain', -10, 1000)


def test_aeroplane_invalid_country():
    with pytest.raises(ValueError):
        make_plane('XXX', '  ', 100, 1000)


def test_aeroplane_none_fields_allowed():
    p = make_plane('XXX', 'Spain', None, None)
    assert p.velocity is None and p.altitude is None


def test_filter_by_altitude_swapped_bounds():
    result = filter_by_altitude_range(PLANES, '11000 - 4000')
    assert [p.callsign for p in result] == ['AAA111', 'BBB222']


def test_filter_by_altitude_no_altitude_skipped():
    result = filter_by_altitude_range(PLANES, '0 - 99999')
    assert all(p.altitude is not None for p in result)
