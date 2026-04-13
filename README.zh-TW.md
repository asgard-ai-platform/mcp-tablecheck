# MCP TableCheck

[![Python](https://img.shields.io/pypi/pyversions/mcp-tablecheck)](https://pypi.org/project/mcp-tablecheck/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[TableCheck](https://www.tablecheck.com/) 的 Model Context Protocol 伺服器 — 全球餐廳訂位管理平台。將 84 支 API 端點轉為 AI 可呼叫的工具。

[English](README.md)

[Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。

## 功能特色

- **84 個工具** 涵蓋 10 個 API 分類 — 目錄、可用性、訂位、CRM、POS、候位、訊息等
- **單一 API Key 認證** — 所有端點使用相同的 `AUTHORIZATION` header
- **ToolAnnotations** — 每個工具皆標註 readOnlyHint、destructiveHint、idempotentHint、openWorldHint
- **重試與退避機制** — 自動重試暫時性失敗
- **stdio JSON-RPC 2.0** — 標準 MCP 傳輸協定

## 工具列表

### 目錄 (3 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `search_shops` | GET | 依地點、料理類型、預算搜尋餐廳 |
| `get_shop` | GET | 以 ID 取得餐廳詳情 |
| `get_cuisines` | GET | 列出所有料理類型 |

### 可用性 (5 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `search_availability` | GET | 搜尋可訂位餐廳 |
| `get_shop_availability` | GET | 取得特定餐廳可用性 |
| `get_timetable` | GET | 取得餐廳時間表 |
| `get_calendar` | GET | 取得餐廳日曆 |
| `get_availability_tables` | GET | 取得可用桌位 |

### 訂位管理 (10 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `create_blockage` | POST | 建立時段封鎖 |
| `update_blockage` | PUT | 更新封鎖 |
| `delete_blockage` | DELETE | 刪除封鎖 |
| `get_reservations` | GET | 列出訂位 |
| `get_reservation` | GET | 取得訂位詳情 |
| `create_reservation` | POST | 建立訂位 |
| `update_reservation` | PUT | 更新訂位 |
| `cancel_reservation` | DELETE | 取消訂位 |
| `get_reservation_flags` | GET | 取得訂位旗標 |
| `get_booking_shops` | GET | 列出可訂位店鋪 |

### 消費者訂位 (2 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_web_reservations` | GET | 列出消費者網路訂位 |
| `get_web_reservation` | GET | 以 ID 或參考編號取得訂位 |

### CRM (19 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_crm_reservations` | GET | 列出 CRM 訂位 |
| `create_crm_reservation` | POST | 建立 CRM 訂位 |
| `get_crm_reservation` | GET | 取得 CRM 訂位詳情 |
| `update_crm_reservation` | PUT | 更新 CRM 訂位 |
| `get_crm_reservation_flags` | GET | 取得 CRM 訂位旗標 |
| `get_customers` | GET | 列出顧客 |
| `create_customer` | POST | 建立顧客 |
| `get_customer` | GET | 取得顧客詳情 |
| `update_customer` | PUT | 更新顧客 |
| `delete_customer` | DELETE | 刪除顧客 |
| `search_customers` | POST | 依條件搜尋顧客 |
| `get_memberships` | GET | 列出會員 |
| `create_membership` | POST | 建立會員 |
| `get_membership` | GET | 取得會員詳情 |
| `update_membership` | PUT | 更新會員 |
| `delete_membership` | DELETE | 刪除會員 |
| `get_membership_programs` | GET | 列出會員方案 |
| `get_crm_shops` | GET | 列出 CRM 店鋪 |
| `get_franchises` | GET | 列出加盟店 |

### POS (12 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_pos_shops` | GET | 列出 POS 店鋪 |
| `get_pos_journals` | GET | 列出 POS 日誌 |
| `create_pos_journal` | POST | 建立 POS 日誌 |
| `get_pos_journal` | GET | 取得 POS 日誌詳情 |
| `update_pos_journal` | PUT | 更新 POS 日誌 |
| `delete_pos_journal` | DELETE | 刪除 POS 日誌 |
| `void_pos_journal` | POST | 作廢 POS 日誌 |
| `get_pos_reservations` | GET | 列出 POS 訂位 |
| `get_pos_reservation` | GET | 取得 POS 訂位詳情 |
| `get_pos_tables` | GET | 列出 POS 桌位 |
| `show_table_status` | POST | 顯示桌位狀態 |
| `update_table_status` | PUT | 更新桌位狀態 |

### 候位管理 (6 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_waitlist_shop` | GET | 取得候位店鋪資訊 |
| `get_waitlist` | GET | 列出候位清單 |
| `create_waitlist_entry` | POST | 建立候位 |
| `get_waitlist_entry` | GET | 取得候位詳情 |
| `update_waitlist_entry` | PUT | 更新候位 |
| `cancel_waitlist_entry` | PUT | 取消候位 |

### 店鋪設定 (2 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_site_shops` | GET | 列出店鋪 |
| `get_site_shop` | GET | 取得店鋪詳情 |

### Webhook 同步 (10 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_webhooks` | GET | 列出 Webhook |
| `create_webhook` | POST | 建立 Webhook |
| `get_webhook` | GET | 取得 Webhook 詳情 |
| `update_webhook` | PUT | 更新 Webhook |
| `delete_webhook` | DELETE | 刪除 Webhook |
| `get_sync_account` | GET | 取得同步帳號 |
| `update_sync_account` | PUT | 更新同步帳號 |
| `get_sync_events` | GET | 列出同步事件 |
| `get_sync_event` | GET | 取得同步事件詳情 |
| `delete_sync_event` | DELETE | 刪除同步事件 |

### 訊息通知 (15 tools)

| 工具 | 方法 | 說明 |
|------|------|------|
| `get_messaging_shops` | GET | 列出訊息店鋪 |
| `get_messaging_shop` | GET | 取得訊息店鋪詳情 |
| `get_messaging_account` | GET | 取得訊息帳號 |
| `update_messaging_account` | PUT | 更新訊息帳號 |
| `get_messaging_webhooks` | GET | 列出訊息 Webhook |
| `create_messaging_webhook` | POST | 建立訊息 Webhook |
| `get_messaging_webhook` | GET | 取得訊息 Webhook 詳情 |
| `update_messaging_webhook` | PUT | 更新訊息 Webhook |
| `delete_messaging_webhook` | DELETE | 刪除訊息 Webhook |
| `get_message_config` | GET | 取得訊息設定 |
| `update_message_config` | PUT | 更新訊息設定 |
| `delete_message_config` | DELETE | 刪除訊息設定 |
| `get_message_events` | GET | 列出訊息事件 |
| `get_message_event` | GET | 取得訊息事件詳情 |
| `delete_message_event` | DELETE | 刪除訊息事件 |

## 快速開始

### 從 PyPI 安裝

```bash
pip install mcp-tablecheck
```

### 或 clone 並本地安裝

```bash
git clone https://github.com/asgard-ai-platform/mcp-tablecheck.git
cd mcp-tablecheck
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 設定環境

```bash
cp .env.example .env
# 編輯 .env 填入你的 TableCheck API Key
```

| 環境變數 | 說明 |
|----------|------|
| `TABLECHECK_API_KEY` | 你的 TableCheck API Key（必填） |
| `TABLECHECK_BASE_URL` | API 基礎 URL（預設：`https://api.tablecheck.com`） |

### 啟動

```bash
python mcp_server.py
```

### Claude Code 整合

此專案包含 `.mcp.json` 供自動發現。加入你的 Claude Code 設定：

```json
{
  "mcpServers": {
    "tablecheck": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-tablecheck",
      "env": {
        "TABLECHECK_API_KEY": "your_api_key"
      }
    }
  }
}
```

## 授權條款

[MIT](LICENSE) — Copyright (c) 2026 Asgard AI Platform (肆佳科技股份有限公司)
