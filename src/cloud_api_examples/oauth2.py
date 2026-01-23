from __future__ import annotations

from dataclasses import dataclass
import time
import requests
from .errors import AuthError


@dataclass
class OAuthToken:
    access_token: str
    refresh_token: str | None
    token_type: str
    expires_at: float  # unix ts (seconds)

    @property
    def is_expired(self) -> bool:
        # refresh a bit early to avoid race conditions
        return time.time() > (self.expires_at - 30)


class OAuth2Client:
    """
    Minimal OAuth2 token client.
    """

    def __init__(
        self,
        token_url: str,
        client_id: str,
        username: str,
        password: str,
        timeout_s: float = 30.0,
    ):
        self.token_url = token_url
        self.client_id = client_id
        self.username = username
        self.password = password
        self.timeout_s = timeout_s
        self.headers = {
            "Content-Type": "application/x-amz-json-1.1",
            "X-Amz-Target": "AWSCognitoIdentityProviderService.InitiateAuth",
        }
        self.token = self.login()

    def login(self) -> OAuthToken:
        payload = {
            "AuthFlow": "USER_PASSWORD_AUTH",
            "ClientId": self.client_id,
            "AuthParameters": {
                "USERNAME": self.username,
                "PASSWORD": self.password,
            },
        }
        response = requests.post(self.token_url, json=payload, headers=self.headers)
        if "AuthenticationResult" in response.json():
            return OAuthToken(
                access_token=response.json()['AuthenticationResult']['AccessToken'],
                refresh_token=response.json()['AuthenticationResult']['RefreshToken'],
                token_type=response.json()['AuthenticationResult']['TokenType'],
                expires_at=time.time() + response.json()['AuthenticationResult']['ExpiresIn'],
            )
        else:
            raise AuthError(response.status_code, response.json())

    def refresh(self) -> OAuthToken:
        payload = {
            "AuthFlow": "REFRESH_TOKEN_AUTH",
            "ClientId": "793m9s019pdvd0bmgsbnssm2ea",
            "AuthParameters": {
                "REFRESH_TOKEN": f"{self.token.refresh_token}",
            },
        }
        response = requests.post(self.token_url, json=payload, headers=self.headers)

        if "AuthenticationResult" in response.json():
            self.token.access_token = response.json()['AuthenticationResult']['AccessToken']
            self.token.expires_at = response.json()['AuthenticationResult']['ExpiresIn']
        else:
            raise AuthError(response.status_code, response.json())
        return self.token

    def get_access_token(self,) -> str:
        if (self.token and not self.token.is_expired):
            return self.token.access_token
        else:
            self.refresh()
            return self.token.access_token

    def get_token_type(self,) -> str:
        if (self.token and not self.token.is_expired):
            return self.token.token_type
        else:
            self.refresh()
            return self.token.access_token