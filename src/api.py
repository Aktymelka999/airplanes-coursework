from abc import ABC, abstractmethod

import requests


class BaseAPI(ABC):
    @abstractmethod
    def get_data(self, *args, **kwargs):
        pass


class NominatimAPI(BaseAPI):
    BASE_URL = 'https://nominatim.openstreetmap.org/search'

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'airplanes_coursework_kseniya'})

    def get_data(self, country_name: str):
        params = {
            'q': country_name,
            'format': 'json',
            'limit': 1,
            'addressdetails': 0,
        }
        resp = self.session.get(self.BASE_URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            return None
        # boundingbox: [south, north, west, east]
        bbox = data[0].get('boundingbox')
        if bbox is None:
            return None
        return {
            'country': country_name,
            'bbox': [float(x) for x in bbox],
        }


class OpenSkyAPI(BaseAPI):
    BASE_URL = 'https://opensky-network.org/api/states/all'

    def __init__(self):
        self.session = requests.Session()

    def get_data(self, bbox=None):
        """
        bbox: [min_lat, max_lat, min_lon, max_lon]
        Если bbox нет — вернёт все самолёты (может быть много).
        """
        params = {}
        if bbox:
            min_lat, max_lat, min_lon, max_lon = bbox
            params.update({
                'lamin': min_lat,
                'lamax': max_lat,
                'lomin': min_lon,
                'lomax': max_lon,
            })
        resp = self.session.get(self.BASE_URL, params=params, timeout=15)
        resp.raise_for_status()
        return resp.json()
