from __future__ import annotations

from .config import Settings
from .oauth2 import OAuth2Client
from .http import HttpClient
from .ocpp import OcppClient


class CloudApiClient:
    def __init__(self, settings: Settings, username: str, password: str):
        self.settings = settings
        self.oauth = OAuth2Client(
            token_url=settings.oauth_token_url,
            client_id=settings.oauth_client_id,
            username=username,
            password=password
        )
        self.http = HttpClient(
            base_url=self.settings.api_base_url,
            token=self.oauth,
            timeout_s=self.settings.request_timeout_s,
        )
        self.ocpp = OcppClient(http=self.http)

    # Convenience wrappers
    def get(self, path: str, **kwargs):
        return self.http.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self.http.request("POST", path, **kwargs)
