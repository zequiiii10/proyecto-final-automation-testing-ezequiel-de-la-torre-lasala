import logging
import requests


class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logging.info("API %s %s", method, url)
        response = self.session.request(method, url, timeout=20, **kwargs)
        logging.info("HTTP %s | %.3f s", response.status_code, response.elapsed.total_seconds())
        return response

    def close(self):
        self.session.close()
