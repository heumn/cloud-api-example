class CloudApiError(Exception):
    pass


class AuthError(CloudApiError):
    pass


class HttpError(CloudApiError):
    def __init__(self, status_code: int, message: str, payload: object | None = None):
        super().__init__(f"HTTP {status_code}: {message}")
        self.status_code = status_code
        self.payload = payload


class OcppTimeoutError(CloudApiError):
    pass
