from __future__ import annotations

from typing import Any

import requests


class KOREClient:
    def __init__(self, base_url: str, token: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.token = token

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    def activate_sim(self, account_id: str, sim_id: str) -> dict[str, Any]:
        return self._post(f"/accounts/{account_id}/sims/{sim_id}/activate")

    def deactivate_sim(self, account_id: str, sim_id: str) -> dict[str, Any]:
        return self._post(f"/accounts/{account_id}/sims/{sim_id}/deactivate")

    def get_usage(self, account_id: str, sim_id: str) -> dict[str, Any]:
        return self._get(f"/accounts/{account_id}/sims/{sim_id}/usage")

    def _post(self, path: str) -> dict[str, Any]:
        resp = requests.post(f"{self.base_url}{path}", headers=self._headers(), timeout=15)
        return self._validate(resp)

    def _get(self, path: str) -> dict[str, Any]:
        resp = requests.get(f"{self.base_url}{path}", headers=self._headers(), timeout=15)
        return self._validate(resp)

    @staticmethod
    def _validate(resp: requests.Response) -> dict[str, Any]:
        if resp.status_code >= 400:
            raise RuntimeError(f"KORE API error {resp.status_code}: {resp.text}")
        data = resp.json() if resp.text else {}
        return data if isinstance(data, dict) else {"data": data}
