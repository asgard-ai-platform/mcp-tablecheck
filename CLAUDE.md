# CLAUDE.md — mcp-tablecheck

## 專案概覽
TableCheck 餐廳訂位管理平台 MCP Server。提供 84 個工具，覆蓋 10 個 API 分類。

## 認證
- 單一 API Key 認證（模式 A — Header-based）
- 所有 API 透過 `AUTHORIZATION` header 傳遞 API Key
- 環境變數：`TABLECHECK_API_KEY`

## 架構
- `app.py` — FastMCP 單例
- `config/settings.py` — 10 組 ENDPOINTS dict + 10 個 URL builder
- `tools/base_tool.py` — 共用 HTTP 函式（GET/POST/PUT/DELETE + 重試）
- `tools/*_tools.py` — 10 個分類工具模組

## API 分類

| # | 模組 | Tools | 說明 |
|---|------|-------|------|
| 1 | directory_tools | 3 | 餐廳目錄搜尋 |
| 2 | availability_tools | 5 | 訂位可用性 |
| 3 | booking_tools | 10 | 訂位管理 |
| 4 | web_booking_tools | 2 | 消費者訂位查詢 |
| 5 | crm_tools | 19 | 顧客/會員 CRM |
| 6 | pos_tools | 12 | POS 整合 |
| 7 | waitlist_tools | 6 | 候位管理 |
| 8 | site_tools | 2 | 店鋪設定 |
| 9 | sync_tools | 10 | Webhook 同步 |
| 10 | messaging_tools | 15 | 訊息通知 |

## 常用指令

```bash
# 載入測試（84 tools）
python3 tests/test_all_tools.py

# 連線測試
export TABLECHECK_API_KEY=your_key
python3 scripts/auth/test_connection.py

# 啟動
python mcp_server.py
```

## 注意事項
- MCP SDK ≥1.6 required（1.27.0 tested）
- 所有工具均已標註 `ToolAnnotations`（readOnlyHint, destructiveHint, idempotentHint, openWorldHint）
- GET/search → readOnlyHint=True; POST/create → destructiveHint=False, idempotentHint=False; PUT/update → idempotentHint=True; DELETE → destructiveHint=True, idempotentHint=True
