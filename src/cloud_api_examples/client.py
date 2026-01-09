from __future__ import annotations

from .config import Settings
#from .oauth2 import OAuth2Client, TokenStore
from .http import HttpClient
from .ocpp import OcppClient


class CloudApiClient:
    def __init__(self, settings: Settings):
        # store = TokenStore(settings.token_cache_path)
        # oauth = OAuth2Client(
        #     token_url=settings.oauth_token_url,
        #     client_id=settings.oauth_client_id,
        #     client_secret=settings.oauth_client_secret,
        #     token_store=store,
        #     timeout_s=settings.request_timeout_s,
        # )
        http = HttpClient(
            base_url=settings.api_base_url,
            #oauth=oauth,
            bearer_token=settings.bearer_token,            
            timeout_s=settings.request_timeout_s,
        )

        self.settings = settings
        #self.oauth = oauth
        self.bearer_token = settings.bearer_token
        self.charger_id = settings.charger_id
        self.http = http
        self.ocpp = OcppClient(http=http)

    # Convenience wrappers
    def get(self, path: str, **kwargs):
        return self.http.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self.http.request("POST", path, **kwargs)
