from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

from .errors import OcppTimeoutError, HttpError
from .http import HttpClient


@dataclass
class OcppClient:
    http: HttpClient

    # You can tune defaults per API behavior
    default_poll_interval_s: float = 1.0
    default_timeout_s: float = 30.0

    def send_ocpp(self, submit_path: str, payload: dict) -> str:
        """
        Submit OCPP request via API.
        Expected response contains a correlation token, e.g. {"apiCorrelationToken": "..."}.        
        """
        resp = self.http.request("POST", submit_path, json=payload)
        if resp.status_code not in [202]:
            raise HttpError(resp.status_code, f"API Unexpected status code calling POST {submit_path}", payload)
        
        #token = resp.get("replyToken") or resp.get("reply_token") or resp.get("token")
        token = resp.get("apiCorrelationToken")
        if not token:
            raise ValueError(f"Could not find reply token in response: {resp}")
        return token

    def poll_reply(
        self,
        reply_path_template: str,
        reply_token: str,
        *,
        poll_interval_s: float | None = None,
        timeout_s: float | None = None,
    ) -> Any:
        """
        Poll until the OCPP reply is ready.

        Expected payload shape (example):
        {
        "results": [
            {
            "chargingStationId": "...",
            "commandResult": { "status": "ACCEPTED", ... },
            "resultTime": "..."
            }
        ],
        "commandTime": "..."
        }

        Readiness:
        - ready when we have at least one result AND all results have a terminal status
        - keep polling if results are missing/empty or status indicates in-progress
        """
        poll_interval = poll_interval_s or self.default_poll_interval_s
        timeout = timeout_s or self.default_timeout_s

        deadline = time.time() + timeout
        
        while time.time() < deadline:
            path = reply_path_template.format(token=reply_token)
            
            resp = self.http.request("GET", path)
            
            # Common patterns:
            # {"results": [{"chargingStationId": "...","commandResult": { "status": "ACCEPTED", ... }
            status = ( 
                resp.get("results", [{}])[0]
                    .get("commandResult", {})
                    .get("status", "")
            )
            print(status)
            if status == "ACCEPTED":                
                return resp.get("results", [{}])[0].get("commandResult", {}).get("reportData","")
            else:
                print("Reply not ready, wainting......")
                time.sleep(poll_interval)
                continue

        raise OcppTimeoutError(f"Timed out after {timeout}s polling reply for token={reply_token}")
