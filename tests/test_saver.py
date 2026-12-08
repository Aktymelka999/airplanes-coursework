from src.aeroplane import Aeroplane
from src.saver import JSONSaver


def make_plane(callsign):
    return Aeroplane(callsign, 'Spain', 200.0, 10000.0)


def test_add_and_get(tmp_path):
    saver = JSONSaver(str(tmp_path / 'test.json'))
    saver.add_aeroplane(make_plane('AAA111'))
    got = saver.get_aeroplanes()
    assert len(got) == 1 and got[0].callsign == 'AAA111'


def test_no_duplicates(tmp_path):
    saver = JSONSaver(str(tmp_path / 'test.json'))
    saver.add_aeroplane(make_plane('AAA111'))
    saver.add_aeroplane(make_plane('AAA111'))
    assert len(saver.get_aeroplanes()) == 1


def test_delete(tmp_path):
    saver = JSONSaver(str(tmp_path / 'test.json'))
    plane = make_plane('AAA111')
    saver.add_aeroplane(plane)
    saver.delete_aeroplane(plane)
    assert saver.get_aeroplanes() == []


def test_get_by_country(tmp_path):
    saver = JSONSaver(str(tmp_path / 'test.json'))
    saver.add_aeroplane(Aeroplane('AAA', 'Spain', 100.0, 9000.0))
    saver.add_aeroplane(Aeroplane('BBB', 'Portugal', 100.0, 9000.0))
    got = saver.get_aeroplanes(country='Portugal')
    assert [p.callsign for p in got] == ['BBB']


def test_corrupt_file(tmp_path):
    f = tmp_path / 'test.json'
    f.write_text('не json', encoding='utf-8')
    saver = JSONSaver(str(f))
    assert saver.get_aeroplanes() == []
