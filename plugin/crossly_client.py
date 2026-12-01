"""Small HTTPS client for the Crossly seller API (https://crossly.net/api/v1)."""
from typing import Any
from urllib.parse import quote

import requests

BASE_URL = "https://crossly.net/api"
TIMEOUT = 30


class CrosslyError(Exception):
    pass


class CrosslyClient:
    def __init__(self, token: str):
        if not token:
            raise CrosslyError("A Crossly personal access token is required.")
        self._headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "User-Agent": "crossly-dify-plugin/0.0.1",
        }

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = requests.request(method, BASE_URL + path, headers=self._headers, timeout=TIMEOUT, **kwargs)
        if response.status_code == 401:
            raise CrosslyError("Crossly rejected the token (401). Create a new personal access token in Crossly.")
        if response.status_code == 403:
            raise CrosslyError(f"The token lacks a scope this action needs (403): {_message(response)}")
        if response.status_code >= 400:
            raise CrosslyError(f"Crossly API error {response.status_code}: {_message(response)}")
        if not response.content:
            return {}
        return response.json()

    def get(self, path: str, params: dict | None = None) -> Any:
        return self._request("GET", path, params=params or None)

    def post(self, path: str, json: dict) -> Any:
        return self._request("POST", path, json=json)


def _message(response: requests.Response) -> str:
    try:
        body = response.json()
        err = body.get("error") if isinstance(body, dict) else None
        if isinstance(err, dict):
            return str(err.get("message") or err.get("code") or body)[:500]
        return str(err or body.get("message") or body)[:500]
    except ValueError:
        return response.text[:500]


def pick(params: dict, *names: str) -> dict:
    out = {}
    for name in names:
        value = params.get(name)
        if value is None or value == "":
            continue
        if isinstance(value, float) and value.is_integer():
            value = int(value)
        out[name] = value
    return out


def csv(params: dict, name: str) -> list[str]:
    values = [v.strip() for v in str(params.get(name) or "").split(",") if v.strip()]
    if not values:
        raise CrosslyError(f"{name} is required")
    return values


def seg(params: dict, name: str) -> str:
    value = str(params.get(name) or "").strip()
    if not value:
        raise CrosslyError(f"{name} is required")
    return quote(value, safe="")
