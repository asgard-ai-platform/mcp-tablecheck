"""
TableCheck API 基底工具 — HTTP 請求、重試、錯誤處理共用邏輯

所有 API 使用統一 API Key 認證（AUTHORIZATION header）。
支援 REST 全方法（GET/POST/PUT/DELETE）。
"""
import sys
import os
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import requests

from config.settings import get_headers


def _retry_request(request_fn, retries=3):
    """帶重試的 HTTP 請求執行器"""
    for attempt in range(retries):
        try:
            response = request_fn()
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as exc:
            status = exc.response.status_code if exc.response else 0
            if status < 500 or attempt == retries - 1:
                return {"error": str(exc), "code": status}
            time.sleep(2 ** attempt)
        except requests.exceptions.RequestException as exc:
            if attempt == retries - 1:
                return {"error": str(exc), "code": 0}
            time.sleep(2 ** attempt)

    return {"error": "Max retries exceeded", "code": 0}


def api_get(url_fn, endpoint_key, params=None, retries=3, **path_params):
    """發送 GET 請求到 TableCheck API，回傳 JSON。含自動重試。"""
    url = url_fn(endpoint_key, **path_params)
    headers = get_headers()
    return _retry_request(
        lambda: requests.get(url, params=params, headers=headers, timeout=60),
        retries=retries,
    )


def api_post(url_fn, endpoint_key, payload=None, retries=1, **path_params):
    """發送 POST 請求到 TableCheck API，回傳 JSON。寫入操作預設不重試。"""
    url = url_fn(endpoint_key, **path_params)
    headers = get_headers()
    return _retry_request(
        lambda: requests.post(url, json=payload, headers=headers, timeout=60),
        retries=retries,
    )


def api_put(url_fn, endpoint_key, payload=None, retries=1, **path_params):
    """發送 PUT 請求到 TableCheck API，回傳 JSON。寫入操作預設不重試。"""
    url = url_fn(endpoint_key, **path_params)
    headers = get_headers()
    return _retry_request(
        lambda: requests.put(url, json=payload, headers=headers, timeout=60),
        retries=retries,
    )


def api_delete(url_fn, endpoint_key, params=None, retries=1, **path_params):
    """發送 DELETE 請求到 TableCheck API，回傳 JSON。"""
    url = url_fn(endpoint_key, **path_params)
    headers = get_headers()
    return _retry_request(
        lambda: requests.delete(url, params=params, headers=headers, timeout=60),
        retries=retries,
    )
