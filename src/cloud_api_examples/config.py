from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    api_base_url: str
    oauth_token_url: str
    oauth_client_id: str
    request_timeout_s: float = 30.0


def load_settings() -> Settings:
    api_base_url = os.environ["API_BASE_URL"].rstrip("/")
    oauth_token_url = os.environ["OAUTH2_URL"].rstrip("/")
    oauth_client_id = os.environ["CLIENT_ID"]
    request_timeout_s = float(os.environ.get("REQUEST_TIMEOUT_S", "30"))

    return Settings(
        api_base_url=api_base_url,
        oauth_token_url=oauth_token_url,
        oauth_client_id=oauth_client_id,
        request_timeout_s=request_timeout_s
    )
