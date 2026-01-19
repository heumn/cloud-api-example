class CloudApiError(Exception):
    pass


class AuthError(CloudApiError):
    def __init__(self, status_code: int, message: str):
        super().__init__(f"Authentication Error {status_code}: {message}")
        self.status_code = status_code
        self.message = message


class HttpError(CloudApiError):
    def __init__(self, status_code: int, message: str):
        super().__init__(f"HTTP {status_code}: {message}")
        self.status_code = status_code
        self.message = message


class OcppTimeoutError(CloudApiError):
    pass
