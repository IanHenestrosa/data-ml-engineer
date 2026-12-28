class APIError(Exception):
    pass


class PermissionDeniedError(APIError):
    pass


class RateLimitError(APIError):
    pass
