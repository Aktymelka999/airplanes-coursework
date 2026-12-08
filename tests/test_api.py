from unittest.mock import MagicMock, patch

from src.api import NominatimAPI, OpenSkyAPI


def make_response(json_data, status_code=200):
    resp = MagicMock()
    resp.status_code = status_code
    resp.json.return_value = json_data
    resp.raise_for_status.side_effect = (
        None if status_code == 200 else RuntimeError('HTTP error')
    )
    return resp


def test_nominatim_success():
    api = NominatimAPI()
    fake = make_response([{'boundingbox': ['27.4', '43.9', '-18.3', '4.5']}])
    with patch.object(api.session, 'get', return_value=fake):
        result = api.get_data('Spain')
    assert result == {'country': 'Spain', 'bbox': [27.4, 43.9, -18.3, 4.5]}


def test_nominatim_not_found():
    api = NominatimAPI()
    fake = make_response([])
    with patch.object(api.session, 'get', return_value=fake):
        assert api.get_data('Atlantis') is None


def test_nominatim_no_bbox():
    api = NominatimAPI()
    fake = make_response([{'display_name': 'Spain'}])
    with patch.object(api.session, 'get', return_value=fake):
        assert api.get_data('Spain') is None


def test_opensky_with_bbox():
    api = OpenSkyAPI()
    fake = make_response({'time': 1700000000, 'states': [['abc', 'TEST', 'Spain']]})
    with patch.object(api.session, 'get', return_value=fake) as mock_get:
        result = api.get_data(bbox=[1.0, 2.0, 3.0, 4.0])
    assert result['states'][0][0] == 'abc'
    params = mock_get.call_args.kwargs['params']
    assert params['lamin'] == 1.0 and params['lomax'] == 4.0


def test_opensky_without_bbox():
    api = OpenSkyAPI()
    fake = make_response({'states': None})
    with patch.object(api.session, 'get', return_value=fake) as mock_get:
        api.get_data()
    assert mock_get.call_args.kwargs['params'] == {}
