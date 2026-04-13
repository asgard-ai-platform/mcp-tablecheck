#!/usr/bin/env python3
"""
TableCheck API MCP Server — 供 Claude Code / Claude Cowork 調用

透過 MCP Python SDK stdio 傳輸，暴露 TableCheck API 工具。
涵蓋 10 個 API 分類（Directory, Availability, Booking, Web Booking,
CRM, POS, Waitlist, Site Controller, Sync, Messaging）。

使用方式:
  1. 在 .mcp.json 中設定（見專案根目錄範例）
  2. 或手動啟動: python mcp_server.py
"""
import sys
import os

# 確保能 import tools 模組與 app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 匯入工具模組以觸發 @mcp.tool() 裝飾器的副作用（工具註冊）
# --- Cat.1 Directory (3 tools) ---
import tools.directory_tools       # noqa: F401
# --- Cat.2 Availability (5 tools) ---
import tools.availability_tools    # noqa: F401
# --- Cat.3 Booking (10 tools) ---
import tools.booking_tools         # noqa: F401
# --- Cat.4 Web Booking (2 tools) ---
import tools.web_booking_tools     # noqa: F401
# --- Cat.5 CRM (19 tools) ---
import tools.crm_tools             # noqa: F401
# --- Cat.6 POS (12 tools) ---
import tools.pos_tools             # noqa: F401
# --- Cat.7 Waitlist (6 tools) ---
import tools.waitlist_tools        # noqa: F401
# --- Cat.8 Site Controller (2 tools) ---
import tools.site_tools            # noqa: F401
# --- Cat.9 Sync (10 tools) ---
import tools.sync_tools            # noqa: F401
# --- Cat.10 Messaging (15 tools) ---
import tools.messaging_tools       # noqa: F401

from app import mcp


def main():
    mcp.run()  # 預設 stdio transport


if __name__ == "__main__":
    main()
