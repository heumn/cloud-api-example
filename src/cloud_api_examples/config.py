from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    api_base_url: str

    # oauth_token_url: str
    # oauth_client_id: str
    # oauth_client_secret: str

    # # Optional, depending on grant type
    # oauth_username: str | None = None
    # oauth_password: str | None = None
    # oauth_redirect_uri: str | None = None

    # token_cache_path: str = ".token_cache.json"
    bearer_token: str
    charger_id: str

    request_timeout_s: float = 30.0


def load_settings() -> Settings:
    api_base_url = os.environ["API_BASE_URL"].rstrip("/")

    return Settings(
        api_base_url=api_base_url,
        # oauth_token_url=os.environ["OAUTH_TOKEN_URL"],
        # oauth_client_id=os.environ["OAUTH_CLIENT_ID"],
        # oauth_client_secret=os.environ["OAUTH_CLIENT_SECRET"],
        # oauth_username=os.environ.get("OAUTH_USERNAME"),
        # oauth_password=os.environ.get("OAUTH_PASSWORD"),
        # oauth_redirect_uri=os.environ.get("OAUTH_REDIRECT_URI"),
        # token_cache_path=os.environ.get("TOKEN_CACHE_PATH", ".token_cache.json"),
        bearer_token=os.environ.get("BEARER_TOKEN"),
        charger_id=os.environ.get("CHARGER_ID"),
        request_timeout_s=float(os.environ.get("REQUEST_TIMEOUT_S", "30")),
    )
