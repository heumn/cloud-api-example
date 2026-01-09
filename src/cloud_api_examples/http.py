from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import requests

from .errors import HttpError
#from .oauth2 import OAuth2Client


@dataclass
class HttpClient:
    base_url: str
    #oauth: OAuth2Client
    bearer_token: str    
    timeout_s: float = 30.0

    def request(self, method: str, path: str, *, params=None, json=None, headers=None) -> Any:
        #token = self.oauth.get_valid_token()
        token = self.bearer_token
        url = f"{self.base_url}/{path.lstrip('/')}"
        hdrs = dict(headers or {})
        #hdrs["Authorization"] = f"{token.token_type} {token.access_token}"
        hdrs["Authorization"] = f"{token}"
        hdrs.setdefault("Accept", "application/json")

        resp = requests.request(
            method=method.upper(),
            url=url,
            params=params,
            json=json,
            headers=hdrs,
            timeout=self.timeout_s,
        )

        if resp.status_code >= 400:
            raise HttpError(resp.status_code, f"API error calling {method} {path}", payload=_safe_json(resp))

        # If API sometimes returns empty body:
        if not resp.content:
            return None

        # Prefer JSON but allow text
        try:
            return resp.json()
        except Exception:
            return resp.text


def _safe_json(resp: requests.Response):
    try:
        return resp.json()
    except Exception:
        return {"raw": resp.text}
