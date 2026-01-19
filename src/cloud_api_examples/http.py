from __future__ import annotations

from dataclasses import dataclass
from typing import Any
import requests

from .errors import HttpError
from .oauth2 import OAuth2Client


@dataclass
class HttpClient:
    base_url: str
    token: OAuth2Client
    timeout_s: float = 30.0

    def request(self, method: str, path: str, *, params=None, json=None, headers=None) -> Any:
        url = f"{self.base_url}/{path.lstrip('/')}"
        hdrs = dict(headers or {})
        hdrs["Authorization"] = f"{self.token.get_token_type()} {self.token.get_access_token()}"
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
            raise HttpError(resp.status_code,
                            f"API error calling {method} {path}")

        # If API sometimes returns empty body:
        if not resp.content:
            return None

        return resp
