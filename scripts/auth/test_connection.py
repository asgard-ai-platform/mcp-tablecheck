#!/usr/bin/env python3
"""
TableCheck MCP Server 連線測試 — 驗證 API Key 是否有效

使用方式:
  export TABLECHECK_API_KEY=your_api_key
  python scripts/auth/test_connection.py
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from config.settings import get_headers, BASE_URL

import requests


def test_connection():
    """測試 API Key 連線"""
    try:
        headers = get_headers()
    except RuntimeError as e:
        print(f"❌ {e}")
        return False

    url = f"{BASE_URL}/api/directory/v1/cuisines"
    print(f"🔗 Testing connection to {url}")

    try:
        resp = requests.get(url, headers=headers, timeout=30)
        print(f"📡 Status: {resp.status_code}")
        if resp.status_code == 200:
            data = resp.json()
            print(f"✅ Connection successful!")
            if isinstance(data, list):
                print(f"   Found {len(data)} cuisines")
            return True
        elif resp.status_code == 401:
            print("❌ Invalid API Key (401 Unauthorized)")
            return False
        else:
            print(f"⚠️ Unexpected status: {resp.status_code}")
            print(f"   Response: {resp.text[:200]}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection failed: {e}")
        return False


if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)
