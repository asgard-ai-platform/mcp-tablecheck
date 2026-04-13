#!/usr/bin/env python3
"""
TableCheck MCP Server — 全工具載入測試

驗證所有工具模組能正確載入且 tool 函式已註冊。
不需要真實 API Key。
"""
import sys
import os
import asyncio

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

# 設定假 API Key 避免 import 時報錯
os.environ.setdefault("TABLECHECK_API_KEY", "test_key_for_loading")

from app import mcp

# 匯入所有工具模組
import tools.directory_tools       # noqa: F401
import tools.availability_tools    # noqa: F401
import tools.booking_tools         # noqa: F401
import tools.web_booking_tools     # noqa: F401
import tools.crm_tools             # noqa: F401
import tools.pos_tools             # noqa: F401
import tools.waitlist_tools        # noqa: F401
import tools.site_tools            # noqa: F401
import tools.sync_tools            # noqa: F401
import tools.messaging_tools       # noqa: F401


def test_all_tools():
    """驗證所有工具已正確註冊"""
    tools = asyncio.run(mcp.list_tools())

    print(f"\n{'='*60}")
    print(f"TableCheck MCP Server — Tool Registration Report")
    print(f"{'='*60}")
    print(f"Total tools registered: {len(tools)}")
    print(f"{'='*60}\n")

    # 按名稱排序顯示
    for t in sorted(tools, key=lambda x: x.name):
        print(f"  {t.name}")

    print(f"\n{'='*60}")
    print(f"✅ All {len(tools)} tools loaded successfully")
    print(f"{'='*60}")

    # 驗證預期數量
    expected = 84
    assert len(tools) == expected, f"Expected {expected} tools, got {len(tools)}"
    print(f"✅ Tool count matches expected: {expected}")


if __name__ == "__main__":
    test_all_tools()
