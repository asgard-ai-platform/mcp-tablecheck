#!/usr/bin/env python3
"""
TableCheck API 資料結構探查 — 呼叫實際 API 並印出回應結構

用途：
  1. 確認 API 回應格式是否與 OpenAPI spec 一致
  2. 檢查分頁、巢狀物件、ID 格式等細節
  3. 作為開發新 tool 時的快速參考

使用方式:
  export TABLECHECK_API_KEY=your_key
  python scripts/auth/inspect_data_structure.py
"""
import os
import sys
import json
import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

API_KEY = os.environ.get("TABLECHECK_API_KEY", "")
BASE_URL = os.environ.get("TABLECHECK_BASE_URL", "https://api.tablecheck.com")

ENDPOINTS_TO_INSPECT = [
    ("Directory - Shops", "GET", "/api/directory/v1/shops", {"per_page": 2}),
    ("Directory - Cuisines", "GET", "/api/directory/v1/cuisines", {}),
    ("Availability - Shops", "GET", "/api/availability/v1/shops", {"per_page": 2}),
    ("Booking - Reservation Flags", "GET", "/api/booking/v1/reservation_flags", {}),
    ("Booking - Shops", "GET", "/api/booking/v1/shops", {"per_page": 2}),
    ("CRM - Customers", "GET", "/api/crm/v1/customers", {"per_page": 2}),
    ("CRM - Membership Programs", "GET", "/api/crm/v1/membership_programs", {}),
    ("CRM - Shops", "GET", "/api/crm/v1/shops", {"per_page": 2}),
    ("POS - Shops", "GET", "/api/pos/v1/shops", {"per_page": 2}),
    ("Site - Shops", "GET", "/api/site/v1/shops", {"per_page": 2}),
    ("Sync - Webhooks", "GET", "/api/sync/v1/webhooks", {}),
    ("Sync - Account", "GET", "/api/sync/v1/account", {}),
    ("Messaging - Shops", "GET", "/api/messaging/v1/shops", {"per_page": 2}),
    ("Messaging - Account", "GET", "/api/messaging/v1/account", {}),
    ("Messaging - Webhooks", "GET", "/api/messaging/v1/webhooks", {}),
]


def inspect_endpoint(name, method, path, params=None):
    """呼叫單一端點並印出回應結構"""
    url = f"{BASE_URL}{path}"
    headers = {
        "AUTHORIZATION": API_KEY,
        "Content-Type": "application/json",
    }
    print(f"\n{'='*60}")
    print(f"  {name}")
    print(f"  {method} {path}")
    print(f"{'='*60}")

    try:
        resp = requests.get(url, headers=headers, params=params, timeout=30)
        print(f"  Status: {resp.status_code}")
        print(f"  Content-Type: {resp.headers.get('Content-Type', 'N/A')}")

        if resp.status_code == 200:
            data = resp.json()
            print(f"  Response type: {type(data).__name__}")
            if isinstance(data, dict):
                print(f"  Top-level keys: {list(data.keys())}")
                for key, value in data.items():
                    if isinstance(value, list):
                        print(f"    {key}: list[{len(value)} items]")
                        if value:
                            first = value[0]
                            if isinstance(first, dict):
                                print(f"      Item keys: {list(first.keys())}")
                    elif isinstance(value, dict):
                        print(f"    {key}: dict with keys {list(value.keys())}")
                    else:
                        print(f"    {key}: {type(value).__name__} = {repr(value)[:80]}")
            elif isinstance(data, list):
                print(f"  Array of {len(data)} items")
                if data and isinstance(data[0], dict):
                    print(f"  Item keys: {list(data[0].keys())}")
        else:
            print(f"  Error body: {resp.text[:200]}")
    except requests.exceptions.RequestException as e:
        print(f"  Request failed: {e}")


def main():
    if not API_KEY:
        print("ERROR: TABLECHECK_API_KEY not set")
        print("Usage: export TABLECHECK_API_KEY=your_key && python scripts/auth/inspect_data_structure.py")
        sys.exit(1)

    print(f"TableCheck API Data Structure Inspector")
    print(f"Base URL: {BASE_URL}")
    print(f"API Key: {API_KEY[:8]}...{API_KEY[-4:]}" if len(API_KEY) > 12 else f"API Key: {API_KEY}")
    print(f"Endpoints to inspect: {len(ENDPOINTS_TO_INSPECT)}")

    for name, method, path, params in ENDPOINTS_TO_INSPECT:
        inspect_endpoint(name, method, path, params)

    print(f"\n{'='*60}")
    print(f"  Inspection complete — {len(ENDPOINTS_TO_INSPECT)} endpoints checked")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
