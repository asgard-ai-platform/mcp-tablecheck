# TableCheck MCP Server — API 端點盤點清單

> 來源：TableCheck OpenAPI 3.0.0 specs（api.tablecheck.com/api/*/v1/docs.json）
> 認證方式：API Key via `AUTHORIZATION` header（單一認證，模式 A）
> HTTP 方法：REST（GET/POST/PUT/DELETE）
> 狀態圖例：✅ 已實作 ｜ ❌ 未實作 ｜ 🚫 暫不實作（Beta）

## 認證

| 方式 | Header | 說明 |
|------|--------|------|
| ApiKeyAuth | `AUTHORIZATION` | API Key，所有 API 通用 |

## API 分類總覽

| # | API | 版本 | 端點數 | 已實作 | 說明 |
|---|-----|------|--------|--------|------|
| 1 | Directory V1 | 1.0.0 | 3 | ✅ 3/3 | 餐廳目錄搜尋 |
| 2 | Availability V1 | 1.0.0 | 5 | ✅ 5/5 | 訂位可用性查詢 |
| 3 | Booking V1 | 1.0.1 | 11 | ✅ 10/11 | 訂位管理（建立/修改/取消）— Booking V1 原始 OpenAPI 列 11 端點，其中 `GET /booking/v1/shops` 合併為 `get_booking_shops`，實際實作 10 tools |
| 4 | Web Booking V1 | 1.0.0 | 2 | ✅ 2/2 | 消費者訂位查詢 |
| 5 | CRM V1 | 1.0.2 | 17 | ✅ 19/17 | 顧客/會員 CRM — 實際 19 tools（含 customer_search + membership_programs 衍生） |
| 6 | POS V1 | 1.1.0 | 9 | ✅ 12/9 | POS 整合 — 實際 12 tools（含 void_pos_journal + show/update_table_status 拆分） |
| 7 | Waitlist V1 | 1.0.0 | 5 | ✅ 6/5 | 候位管理 — 實際 6 tools（含 cancel_waitlist_entry） |
| 8 | Site Controller V1 | 1.0.0 | 2 | ✅ 2/2 | 店鋪設定查詢 |
| 9 | Sync V1 | 1.0.0 | 7 | ✅ 10/7 | Webhook 同步 — 實際 10 tools（含 CRUD 拆分 + delete_sync_event） |
| 10 | Messaging V1 | 1.0.0 | 11 | ✅ 15/11 | 訊息通知 — 實際 15 tools（含 CRUD 拆分） |
| 11 | Marketing V1 (BETA) | 1.0.0 | 2 | 🚫 0/2 | 行銷訂閱（Beta，暫不實作） |

**Total: 84 tools 已實作**（排除 Marketing Beta 的 2 個端點）

---

## 1. Directory V1 — 餐廳目錄

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 1 | GET | /api/directory/v1/shops | `search_shops` | query | ✅ |
| 2 | GET | /api/directory/v1/shops/{shop_id} | `get_shop` | query | ✅ |
| 3 | GET | /api/directory/v1/cuisines | `get_cuisines` | query | ✅ |

## 2. Availability V1 — 訂位可用性

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 4 | GET | /api/availability/v1/shops | `search_availability` | query | ✅ |
| 5 | GET | /api/availability/v1/shops/{shop_id} | `get_shop_availability` | query | ✅ |
| 6 | GET | /api/availability/v1/timetable/{shop_id} | `get_timetable` | query | ✅ |
| 7 | GET | /api/availability/v1/calendar/{shop_id} | `get_calendar` | query | ✅ |
| 8 | GET | /api/availability/v1/availability_tables/{shop_id} | `get_availability_tables` | query | ✅ |

## 3. Booking V1 — 訂位管理

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 9 | POST | /api/booking/v1/blockages | `create_blockage` | write | ✅ |
| 10 | PUT | /api/booking/v1/blockages/{blockage_id} | `update_blockage` | write | ✅ |
| 11 | DELETE | /api/booking/v1/blockages/{blockage_id} | `delete_blockage` | write | ✅ |
| 12 | GET | /api/booking/v1/reservations | `get_reservations` | query | ✅ |
| 13 | GET | /api/booking/v1/reservations/{reservation_id} | `get_reservation` | query | ✅ |
| 14 | POST | /api/booking/v1/reservations | `create_reservation` | write | ✅ |
| 15 | PUT | /api/booking/v1/reservations/{reservation_id} | `update_reservation` | write | ✅ |
| 16 | DELETE | /api/booking/v1/reservations/{reservation_id} | `cancel_reservation` | write | ✅ |
| 17 | GET | /api/booking/v1/reservation_flags | `get_reservation_flags` | query | ✅ |
| 18 | GET | /api/booking/v1/shops | `get_booking_shops` | query | ✅ |

## 4. Web Booking V1 — 消費者訂位查詢

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 19 | GET | /api/web_booking/v1/reservations | `get_web_reservations` | query | ✅ |
| 20 | GET | /api/web_booking/v1/reservations/{reservation_id_or_ref} | `get_web_reservation` | query | ✅ |

## 5. CRM V1 — 顧客關係管理

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 21 | GET | /api/crm/v1/reservations | `get_crm_reservations` | query | ✅ |
| 22 | POST | /api/crm/v1/reservations | `create_crm_reservation` | write | ✅ |
| 23 | GET | /api/crm/v1/reservations/{reservation_id} | `get_crm_reservation` | query | ✅ |
| 24 | PUT | /api/crm/v1/reservations/{reservation_id} | `update_crm_reservation` | write | ✅ |
| 25 | GET | /api/crm/v1/reservation_flags | `get_crm_reservation_flags` | query | ✅ |
| 26 | GET | /api/crm/v1/customers | `get_customers` | query | ✅ |
| 27 | POST | /api/crm/v1/customers | `create_customer` | write | ✅ |
| 28 | GET | /api/crm/v1/customers/{customer_id} | `get_customer` | query | ✅ |
| 29 | PUT | /api/crm/v1/customers/{customer_id} | `update_customer` | write | ✅ |
| 30 | DELETE | /api/crm/v1/customers/{customer_id} | `delete_customer` | write | ✅ |
| 31 | POST | /api/crm/v1/customer_search | `search_customers` | query | ✅ |
| 32 | GET | /api/crm/v1/memberships | `get_memberships` | query | ✅ |
| 33 | POST | /api/crm/v1/memberships | `create_membership` | write | ✅ |
| 34 | GET | /api/crm/v1/memberships/{membership_id} | `get_membership` | query | ✅ |
| 35 | PUT | /api/crm/v1/memberships/{membership_id} | `update_membership` | write | ✅ |
| 36 | DELETE | /api/crm/v1/memberships/{membership_id} | `delete_membership` | write | ✅ |
| 37 | GET | /api/crm/v1/membership_programs | `get_membership_programs` | query | ✅ |
| 38 | GET | /api/crm/v1/shops | `get_crm_shops` | query | ✅ |
| 39 | GET | /api/crm/v1/franchises | `get_franchises` | query | ✅ |

## 6. POS V1 — POS 系統整合

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 40 | GET | /api/pos/v1/shops | `get_pos_shops` | query | ✅ |
| 41 | GET | /api/pos/v1/shops/{shop_id}/pos_journals | `get_pos_journals` | query | ✅ |
| 42 | POST | /api/pos/v1/shops/{shop_id}/pos_journals | `create_pos_journal` | write | ✅ |
| 43 | GET | /api/pos/v1/shops/{shop_id}/pos_journals/{pos_journal_id} | `get_pos_journal` | query | ✅ |
| 44 | PUT | /api/pos/v1/shops/{shop_id}/pos_journals/{pos_journal_id} | `update_pos_journal` | write | ✅ |
| 45 | DELETE | /api/pos/v1/shops/{shop_id}/pos_journals/{pos_journal_id} | `delete_pos_journal` | write | ✅ |
| 46 | POST | /api/pos/v1/shops/{shop_id}/pos_journals/void | `void_pos_journal` | write | ✅ |
| 47 | GET | /api/pos/v1/shops/{shop_id}/reservations | `get_pos_reservations` | query | ✅ |
| 48 | GET | /api/pos/v1/shops/{shop_id}/reservations/{reservation_id} | `get_pos_reservation` | query | ✅ |
| 49 | GET | /api/pos/v1/shops/{shop_id}/tables | `get_pos_tables` | query | ✅ |
| 50 | POST | /api/pos/v1/shops/{shop_id}/table_status/show | `show_table_status` | query | ✅ |
| 51 | PUT | /api/pos/v1/shops/{shop_id}/table_status/update | `update_table_status` | write | ✅ |

## 7. Waitlist V1 — 候位管理

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 52 | GET | /api/waitlist/v1/shops/{shop_id} | `get_waitlist_shop` | query | ✅ |
| 53 | GET | /api/waitlist/v1/shops/{shop_id}/waitlist | `get_waitlist` | query | ✅ |
| 54 | POST | /api/waitlist/v1/shops/{shop_id}/waitlist | `create_waitlist_entry` | write | ✅ |
| 55 | GET | /api/waitlist/v1/shops/{shop_id}/waitlist/{waitlist_id} | `get_waitlist_entry` | query | ✅ |
| 56 | PUT | /api/waitlist/v1/shops/{shop_id}/waitlist/{waitlist_id} | `update_waitlist_entry` | write | ✅ |
| 57 | PUT | /api/waitlist/v1/shops/{shop_id}/waitlist/{waitlist_id}/cancel | `cancel_waitlist_entry` | write | ✅ |

## 8. Site Controller V1 — 店鋪設定

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 58 | GET | /api/site/v1/shops | `get_site_shops` | query | ✅ |
| 59 | GET | /api/site/v1/shops/{shop_id} | `get_site_shop` | query | ✅ |

## 9. Sync V1 — Webhook 同步

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 60 | GET | /api/sync/v1/webhooks | `get_webhooks` | query | ✅ |
| 61 | POST | /api/sync/v1/webhooks | `create_webhook` | write | ✅ |
| 62 | GET | /api/sync/v1/webhooks/{webhook_id} | `get_webhook` | query | ✅ |
| 63 | PUT | /api/sync/v1/webhooks/{webhook_id} | `update_webhook` | write | ✅ |
| 64 | DELETE | /api/sync/v1/webhooks/{webhook_id} | `delete_webhook` | write | ✅ |
| 65 | GET | /api/sync/v1/account | `get_sync_account` | query | ✅ |
| 66 | PUT | /api/sync/v1/account | `update_sync_account` | write | ✅ |
| 67 | GET | /api/sync/v1/sync_events | `get_sync_events` | query | ✅ |
| 68 | GET | /api/sync/v1/sync_events/{sync_event_id} | `get_sync_event` | query | ✅ |
| 69 | DELETE | /api/sync/v1/sync_events/{sync_event_id} | `delete_sync_event` | write | ✅ |

## 10. Messaging V1 — 訊息通知

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| 70 | GET | /api/messaging/v1/shops | `get_messaging_shops` | query | ✅ |
| 71 | GET | /api/messaging/v1/shops/{shop_id} | `get_messaging_shop` | query | ✅ |
| 72 | GET | /api/messaging/v1/account | `get_messaging_account` | query | ✅ |
| 73 | PUT | /api/messaging/v1/account | `update_messaging_account` | write | ✅ |
| 74 | GET | /api/messaging/v1/webhooks | `get_messaging_webhooks` | query | ✅ |
| 75 | POST | /api/messaging/v1/webhooks | `create_messaging_webhook` | write | ✅ |
| 76 | GET | /api/messaging/v1/webhooks/{webhook_id} | `get_messaging_webhook` | query | ✅ |
| 77 | PUT | /api/messaging/v1/webhooks/{webhook_id} | `update_messaging_webhook` | write | ✅ |
| 78 | DELETE | /api/messaging/v1/webhooks/{webhook_id} | `delete_messaging_webhook` | write | ✅ |
| 79 | GET | /api/messaging/v1/configs/{message_type} | `get_message_config` | query | ✅ |
| 80 | PUT | /api/messaging/v1/configs/{message_type} | `update_message_config` | write | ✅ |
| 81 | DELETE | /api/messaging/v1/configs/{message_type} | `delete_message_config` | write | ✅ |
| 82 | GET | /api/messaging/v1/message_events | `get_message_events` | query | ✅ |
| 83 | GET | /api/messaging/v1/message_events/{message_event_id} | `get_message_event` | query | ✅ |
| 84 | DELETE | /api/messaging/v1/message_events/{message_event_id} | `delete_message_event` | write | ✅ |

## 11. Marketing V1 (BETA — 暫不實作)

| # | Method | Endpoint | Tool Name | Type | Status |
|---|--------|----------|-----------|------|--------|
| — | POST | /api/marketing/v1/subscribe | — | write | 🚫 Beta |
| — | POST | /api/marketing/v1/unsubscribe | — | write | 🚫 Beta |

---

**Total Tools: 84 ✅ 已實作**（排除 Marketing Beta 2 個端點）
