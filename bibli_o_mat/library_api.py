import requests

BASE_URL = "https://metropol-mediensuche.de/services/de/metropolcard"
CONNECT_TIMEOUT_SECONDS = 10
READ_TIMEOUT_SECONDS = 90


class LibraryError(Exception):
    pass


class TokenRejected(LibraryError):
    pass


def call_library(method: str, path: str, token: str | None = None, **kwargs) -> dict:
    headers = {'Authorization': f'Bearer {token}'} if token else {}
    try:
        response = requests.request(
            method, f'{BASE_URL}/{path}', headers=headers,
            timeout=(CONNECT_TIMEOUT_SECONDS, READ_TIMEOUT_SECONDS), **kwargs)
    except requests.RequestException as err:
        raise LibraryError(f'library request to {path} failed: {err}') from err
    if response.status_code == 401 and token:
        raise TokenRejected(f'library rejected the access token for {path}')
    body = _json_or_none(response)
    if not response.ok or body is None:
        detail = body.get('error') if isinstance(body, dict) else None
        raise LibraryError(
            f'library answered {path} with HTTP {response.status_code}'
            + (f': {detail}' if detail else ''))
    return body


def _json_or_none(response: requests.Response):
    try:
        return response.json()
    except ValueError:
        return None
