from urllib.parse import urlparse, parse_qs, urlunparse
from datetime import datetime


class Accesare:
    _counter = 0
    toate_accesarile = []   # listă globală cu accesările serverului

    def __init__(self, ip_client=None, url=None, data=None):
        Accesare._counter += 1
        self.id = Accesare._counter
        self.ip_client = ip_client
        self._url = url
        self._data = data or datetime.now()

        Accesare.toate_accesarile.append(self)

    def lista_parametri(self):
        return [
            ("id", self.id),
            ("ip_client", self.ip_client),
            ("url", self._url),
            ("data", self._data),
        ]

    def url(self):
        return self._url

    def data(self, format_string="%Y-%m-%d %H:%M:%S"):
        return self._data.strftime(format_string)

    def pagina(self):
        parsed = urlparse(self._url)
        return parsed.path or "/"