#!/usr/bin/env python3
"""
TableCheck MCP Server — 單元測試（Unit Tests）

使用 unittest.mock.patch 模擬 HTTP 層，驗證：
1. 每個 tool 函式能正常呼叫並回傳 dict
2. 參數正確傳遞至 HTTP 函式
3. ToolAnnotations 正確設定
4. 錯誤回應格式符合 {"error": ..., "code": N}
5. URL builder 組出正確路徑

不需要真實 API Key，不發出任何 HTTP 請求。
"""
import sys
import os
import asyncio
import pytest
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("TABLECHECK_API_KEY", "test_key_for_unit_tests")

from app import mcp

# Import all tool modules
import tools.directory_tools
import tools.availability_tools
import tools.booking_tools
import tools.web_booking_tools
import tools.crm_tools
import tools.pos_tools
import tools.waitlist_tools
import tools.site_tools
import tools.sync_tools
import tools.messaging_tools

# Import URL builders for URL tests
from config.settings import (
    get_directory_url, get_availability_url, get_booking_url,
    get_web_booking_url, get_crm_url, get_pos_url, get_waitlist_url,
    get_site_url, get_sync_url, get_messaging_url, BASE_URL,
)


# ============================================================
# Fixtures
# ============================================================

MOCK_API_RESPONSE = {"data": [{"id": "shop_001", "name": "Test Shop"}], "total": 1}
MOCK_SINGLE_RESPONSE = {"id": "shop_001", "name": "Test Shop"}
MOCK_ERROR_RESPONSE = {"error": "Not Found", "code": 404}


def _get_all_tools():
    """取得所有已註冊的 MCP tools"""
    return asyncio.run(mcp.list_tools())


ALL_TOOLS = _get_all_tools()
TOOL_MAP = {t.name: t for t in ALL_TOOLS}


# ============================================================
# 1. ToolAnnotations 正確性測試
# ============================================================

class TestToolAnnotations:
    """驗證每個 tool 的 ToolAnnotations 正確設定"""

    def test_total_tool_count(self):
        assert len(ALL_TOOLS) == 84, f"Expected 84 tools, got {len(ALL_TOOLS)}"

    def test_all_tools_have_annotations(self):
        """每個 tool 都必須有 annotations"""
        for t in ALL_TOOLS:
            assert t.annotations is not None, f"{t.name} missing annotations"

    @pytest.mark.parametrize("tool_name", [
        "search_shops", "get_shop", "get_cuisines",
        "search_availability", "get_shop_availability", "get_timetable", "get_calendar", "get_availability_tables",
        "get_reservations", "get_reservation", "get_reservation_flags", "get_booking_shops",
        "get_web_reservations", "get_web_reservation",
        "get_crm_reservations", "get_crm_reservation", "get_crm_reservation_flags",
        "get_customers", "get_customer", "search_customers",
        "get_memberships", "get_membership", "get_membership_programs",
        "get_crm_shops", "get_franchises",
        "get_pos_shops", "get_pos_journals", "get_pos_journal",
        "get_pos_reservations", "get_pos_reservation", "get_pos_tables", "show_table_status",
        "get_waitlist_shop", "get_waitlist", "get_waitlist_entry",
        "get_site_shops", "get_site_shop",
        "get_webhooks", "get_webhook", "get_sync_account", "get_sync_events", "get_sync_event",
        "get_messaging_shops", "get_messaging_shop", "get_messaging_account",
        "get_messaging_webhooks", "get_messaging_webhook",
        "get_message_config", "get_message_events", "get_message_event",
    ])
    def test_read_only_tools(self, tool_name):
        """查詢類 tool 必須 readOnlyHint=True"""
        t = TOOL_MAP[tool_name]
        assert t.annotations.readOnlyHint is True, f"{tool_name} should be readOnly"

    @pytest.mark.parametrize("tool_name", [
        "create_blockage", "create_reservation", "create_crm_reservation",
        "create_customer", "create_membership", "create_pos_journal",
        "create_waitlist_entry", "create_webhook", "create_messaging_webhook",
    ])
    def test_create_tools_annotations(self, tool_name):
        """建立類 tool: readOnly=False, destructive=False, idempotent=False"""
        t = TOOL_MAP[tool_name]
        assert t.annotations.readOnlyHint is False
        assert t.annotations.destructiveHint is False
        assert t.annotations.idempotentHint is False

    @pytest.mark.parametrize("tool_name", [
        "update_blockage", "update_reservation", "update_crm_reservation",
        "update_customer", "update_membership", "update_pos_journal",
        "update_waitlist_entry", "update_webhook",
        "update_sync_account", "update_table_status",
        "update_messaging_account", "update_messaging_webhook", "update_message_config",
    ])
    def test_update_tools_annotations(self, tool_name):
        """更新類 tool: readOnly=False, destructive=False, idempotent=True"""
        t = TOOL_MAP[tool_name]
        assert t.annotations.readOnlyHint is False
        assert t.annotations.destructiveHint is False
        assert t.annotations.idempotentHint is True

    @pytest.mark.parametrize("tool_name", [
        "delete_blockage", "cancel_reservation",
        "delete_customer", "delete_membership",
        "delete_pos_journal", "void_pos_journal",
        "cancel_waitlist_entry",
        "delete_webhook", "delete_sync_event",
        "delete_messaging_webhook", "delete_message_config",
        "delete_message_event",
    ])
    def test_destructive_tools_annotations(self, tool_name):
        """刪除/取消類 tool: readOnly=False, destructive=True, idempotent=True"""
        t = TOOL_MAP[tool_name]
        assert t.annotations.readOnlyHint is False
        assert t.annotations.destructiveHint is True
        assert t.annotations.idempotentHint is True

    def test_all_tools_have_open_world_hint(self):
        """所有 tool 的 openWorldHint 必須為 True"""
        for t in ALL_TOOLS:
            assert t.annotations.openWorldHint is True, f"{t.name} missing openWorldHint=True"


# ============================================================
# 2. URL Builder 測試
# ============================================================

class TestURLBuilders:
    """驗證 URL builder 組出正確的路徑"""

    def test_directory_url_shops(self):
        url = get_directory_url("shops")
        assert url == f"{BASE_URL}/api/directory/v1/shops"

    def test_directory_url_shop_with_id(self):
        url = get_directory_url("shop", shop_id="abc123")
        assert url == f"{BASE_URL}/api/directory/v1/shops/abc123"

    def test_directory_url_cuisines(self):
        url = get_directory_url("cuisines")
        assert url == f"{BASE_URL}/api/directory/v1/cuisines"

    def test_availability_url_timetable(self):
        url = get_availability_url("timetable", shop_id="shop1")
        assert url == f"{BASE_URL}/api/availability/v1/timetable/shop1"

    def test_booking_url_reservations(self):
        url = get_booking_url("reservations")
        assert url == f"{BASE_URL}/api/booking/v1/reservations"

    def test_booking_url_reservation_by_id(self):
        url = get_booking_url("reservation", reservation_id="res123")
        assert url == f"{BASE_URL}/api/booking/v1/reservations/res123"

    def test_pos_url_journals(self):
        url = get_pos_url("pos_journals", shop_id="shop1")
        assert url == f"{BASE_URL}/api/pos/v1/shops/shop1/pos_journals"

    def test_pos_url_journal_by_id(self):
        url = get_pos_url("pos_journal", shop_id="shop1", pos_journal_id="j123")
        assert url == f"{BASE_URL}/api/pos/v1/shops/shop1/pos_journals/j123"

    def test_waitlist_url(self):
        url = get_waitlist_url("waitlist", shop_id="shop1")
        assert url == f"{BASE_URL}/api/waitlist/v1/shops/shop1/waitlist"

    def test_waitlist_url_entry(self):
        url = get_waitlist_url("waitlist_entry", shop_id="shop1", waitlist_id="w1")
        assert url == f"{BASE_URL}/api/waitlist/v1/shops/shop1/waitlist/w1"

    def test_sync_url_webhooks(self):
        url = get_sync_url("webhooks")
        assert url == f"{BASE_URL}/api/sync/v1/webhooks"

    def test_messaging_url_account(self):
        url = get_messaging_url("account")
        assert url == f"{BASE_URL}/api/messaging/v1/account"

    def test_url_encodes_special_chars(self):
        """路徑參數含特殊字元時應做 URL encode"""
        url = get_directory_url("shop", shop_id="id/with?special#chars")
        assert "id%2Fwith%3Fspecial%23chars" in url
        assert "id/with?special#chars" not in url


# ============================================================
# 3. Tool 函式邏輯測試（Mock HTTP）
# ============================================================

class TestDirectoryTools:
    """Directory tools — mock api_get"""

    @patch("tools.directory_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_search_shops_defaults(self, mock_get):
        result = tools.directory_tools.search_shops(
            lat=None, lng=None, cuisine_id=None, budget_dinner_min=None,
            budget_dinner_max=None, budget_lunch_min=None, budget_lunch_max=None,
            tags=None, page=1, per_page=50,
        )
        assert result == MOCK_API_RESPONSE
        mock_get.assert_called_once()
        _, kwargs = mock_get.call_args
        assert kwargs["params"]["page"] == 1

    @patch("tools.directory_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_search_shops_with_filters(self, mock_get):
        result = tools.directory_tools.search_shops(
            lat=35.6762, lng=139.6503, cuisine_id="c1",
            budget_dinner_min=None, budget_dinner_max=None,
            budget_lunch_min=None, budget_lunch_max=None,
            tags=None, page=2, per_page=20,
        )
        assert result == MOCK_API_RESPONSE
        _, kwargs = mock_get.call_args
        assert kwargs["params"]["lat"] == 35.6762
        assert kwargs["params"]["lng"] == 139.6503
        assert kwargs["params"]["cuisine_id"] == "c1"
        assert kwargs["params"]["page"] == 2

    @patch("tools.directory_tools.api_get", return_value=MOCK_SINGLE_RESPONSE)
    def test_get_shop(self, mock_get):
        result = tools.directory_tools.get_shop(shop_id="shop123")
        assert result == MOCK_SINGLE_RESPONSE
        mock_get.assert_called_once_with(get_directory_url, "shop", shop_id="shop123")

    @patch("tools.directory_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_cuisines(self, mock_get):
        result = tools.directory_tools.get_cuisines()
        assert result == MOCK_API_RESPONSE
        mock_get.assert_called_once_with(get_directory_url, "cuisines")


class TestAvailabilityTools:
    """Availability tools — mock api_get"""

    @patch("tools.availability_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_search_availability(self, mock_get):
        result = tools.availability_tools.search_availability(pax=4, datetime_str="2026-04-15T19:00:00")
        assert isinstance(result, dict)
        mock_get.assert_called_once()

    @patch("tools.availability_tools.api_get", return_value=MOCK_SINGLE_RESPONSE)
    def test_get_timetable(self, mock_get):
        result = tools.availability_tools.get_timetable(shop_id="s1", pax=2, date="2026-04-15")
        assert isinstance(result, dict)
        mock_get.assert_called_once()


class TestBookingTools:
    """Booking tools — mock api_post/put/delete/get"""

    @patch("tools.booking_tools.api_post", return_value={"id": "blk_001"})
    def test_create_blockage(self, mock_post):
        result = tools.booking_tools.create_blockage(
            shop_id="shop1", start_at="2026-04-15T19:00:00", pax=4,
            seat_types=None, smoking=None, expiry_ttl=900, table_ids=None,
        )
        assert result["id"] == "blk_001"
        mock_post.assert_called_once()
        _, kwargs = mock_post.call_args
        assert kwargs["payload"]["shop_id"] == "shop1"
        assert kwargs["payload"]["pax"] == 4

    @patch("tools.booking_tools.api_post", return_value={"id": "res_001"})
    def test_create_reservation(self, mock_post):
        result = tools.booking_tools.create_reservation(
            blockage_id="blk_001", shop_id="shop1",
            start_at="2026-04-15T19:00:00", pax=4,
            customer_first_name="Taro", customer_last_name="Yamada",
            customer_email=None, customer_phone=None,
            customer_phone_country_code=None, seat_types=None,
            smoking=None, note=None, purpose=None,
        )
        assert result["id"] == "res_001"
        _, kwargs = mock_post.call_args
        assert kwargs["payload"]["blockage_id"] == "blk_001"
        assert kwargs["payload"]["customer"]["first_name"] == "Taro"

    @patch("tools.booking_tools.api_delete", return_value={"status": "cancelled"})
    def test_cancel_reservation(self, mock_delete):
        result = tools.booking_tools.cancel_reservation(reservation_id="res_001")
        assert result["status"] == "cancelled"
        mock_delete.assert_called_once()

    @patch("tools.booking_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_reservations(self, mock_get):
        result = tools.booking_tools.get_reservations(shop_id="shop1", page=1)
        assert isinstance(result, dict)

    @patch("tools.booking_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_reservation_flags(self, mock_get):
        result = tools.booking_tools.get_reservation_flags()
        assert isinstance(result, dict)


class TestCRMTools:
    """CRM tools — mock api_get/post/put/delete"""

    @patch("tools.crm_tools.api_post", return_value={"id": "cust_001"})
    def test_create_customer(self, mock_post):
        result = tools.crm_tools.create_customer(
            first_name="Taro", last_name="Yamada",
            email=None, phone=None, phone_country_code=None, tags=None, note=None,
        )
        assert result["id"] == "cust_001"

    @patch("tools.crm_tools.api_get", return_value=MOCK_SINGLE_RESPONSE)
    def test_get_customer(self, mock_get):
        result = tools.crm_tools.get_customer(customer_id="cust_001")
        assert isinstance(result, dict)

    @patch("tools.crm_tools.api_put", return_value={"id": "cust_001", "first_name": "Updated"})
    def test_update_customer(self, mock_put):
        result = tools.crm_tools.update_customer(
            customer_id="cust_001", first_name="Updated",
            last_name=None, email=None, phone=None, tags=None, note=None,
        )
        assert result["first_name"] == "Updated"

    @patch("tools.crm_tools.api_delete", return_value={"status": "deleted"})
    def test_delete_customer(self, mock_delete):
        result = tools.crm_tools.delete_customer(customer_id="cust_001")
        assert result["status"] == "deleted"

    @patch("tools.crm_tools.api_post", return_value=MOCK_API_RESPONSE)
    def test_search_customers(self, mock_post):
        result = tools.crm_tools.search_customers(
            query="Taro", shop_id=None, tags=None,
            has_reservation_after=None, has_reservation_before=None,
            page=1, per_page=50,
        )
        assert isinstance(result, dict)

    @patch("tools.crm_tools.api_post", return_value={"id": "mem_001"})
    def test_create_membership(self, mock_post):
        result = tools.crm_tools.create_membership(
            customer_id="cust_001", membership_program_id="prog_001"
        )
        assert result["id"] == "mem_001"

    @patch("tools.crm_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_franchises(self, mock_get):
        result = tools.crm_tools.get_franchises()
        assert isinstance(result, dict)


class TestPOSTools:
    """POS tools — mock HTTP"""

    @patch("tools.pos_tools.api_post", return_value={"id": "j_001"})
    def test_create_pos_journal(self, mock_post):
        result = tools.pos_tools.create_pos_journal(
            shop_id="shop1", receipt_num="R001",
            reservation_id=None, subtotal_amt=None, tax_amt=None,
            discount_amt=None, service_fee_amt=None, total_amt=None,
            settle_amt=None, table_names=None,
        )
        assert result["id"] == "j_001"

    @patch("tools.pos_tools.api_delete", return_value={"status": "deleted"})
    def test_delete_pos_journal(self, mock_delete):
        result = tools.pos_tools.delete_pos_journal(shop_id="shop1", pos_journal_id="j_001")
        assert result["status"] == "deleted"

    @patch("tools.pos_tools.api_post", return_value={"status": "voided"})
    def test_void_pos_journal(self, mock_post):
        result = tools.pos_tools.void_pos_journal(shop_id="shop1", receipt_num="R001")
        assert result["status"] == "voided"

    @patch("tools.pos_tools.api_post", return_value=MOCK_API_RESPONSE)
    def test_show_table_status(self, mock_post):
        result = tools.pos_tools.show_table_status(shop_id="shop1")
        assert isinstance(result, dict)

    @patch("tools.pos_tools.api_put", return_value={"status": "updated"})
    def test_update_table_status(self, mock_put):
        result = tools.pos_tools.update_table_status(shop_id="shop1", status="occupied")
        assert isinstance(result, dict)


class TestWaitlistTools:
    """Waitlist tools — mock HTTP"""

    @patch("tools.waitlist_tools.api_post", return_value={"id": "w_001"})
    def test_create_waitlist_entry(self, mock_post):
        result = tools.waitlist_tools.create_waitlist_entry(
            shop_id="shop1", pax=3,
            customer_first_name=None, customer_last_name=None,
            customer_phone=None, seat_types=None, smoking=None, note=None,
        )
        assert result["id"] == "w_001"

    @patch("tools.waitlist_tools.api_put", return_value={"status": "cancelled"})
    def test_cancel_waitlist_entry(self, mock_put):
        result = tools.waitlist_tools.cancel_waitlist_entry(shop_id="shop1", waitlist_id="w_001")
        assert result["status"] == "cancelled"

    @patch("tools.waitlist_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_waitlist(self, mock_get):
        result = tools.waitlist_tools.get_waitlist(shop_id="shop1")
        assert isinstance(result, dict)


class TestSyncTools:
    """Sync tools — mock HTTP"""

    @patch("tools.sync_tools.api_post", return_value={"id": "wh_001"})
    def test_create_webhook(self, mock_post):
        result = tools.sync_tools.create_webhook(
            url="https://example.com/hook",
            syncable_types="Reservation,Customer",
            event_types="created,updated",
            auth_type="none", auth_config=None,
        )
        assert result["id"] == "wh_001"
        _, kwargs = mock_post.call_args
        assert kwargs["payload"]["syncable_types"] == ["Reservation", "Customer"]
        assert kwargs["payload"]["event_types"] == ["created", "updated"]

    def test_create_webhook_invalid_auth_config(self):
        """auth_config 為無效 JSON 時應回傳 error，不 raise"""
        result = tools.sync_tools.create_webhook(
            url="https://example.com/hook",
            syncable_types="Reservation",
            event_types="created",
            auth_config="not-valid-json{{"
        )
        assert "error" in result
        assert result["code"] == 400

    @patch("tools.sync_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_webhooks(self, mock_get):
        result = tools.sync_tools.get_webhooks()
        assert isinstance(result, dict)

    @patch("tools.sync_tools.api_delete", return_value={"status": "deleted"})
    def test_delete_sync_event(self, mock_delete):
        result = tools.sync_tools.delete_sync_event(sync_event_id="evt_001")
        assert result["status"] == "deleted"


class TestMessagingTools:
    """Messaging tools — mock HTTP"""

    @patch("tools.messaging_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_messaging_shops(self, mock_get):
        result = tools.messaging_tools.get_messaging_shops()
        assert isinstance(result, dict)

    @patch("tools.messaging_tools.api_post", return_value={"id": "mwh_001"})
    def test_create_messaging_webhook(self, mock_post):
        result = tools.messaging_tools.create_messaging_webhook(url="https://example.com/msg")
        assert result["id"] == "mwh_001"

    @patch("tools.messaging_tools.api_put", return_value={"enabled": True})
    def test_update_message_config(self, mock_put):
        result = tools.messaging_tools.update_message_config(
            message_type="reservation_confirmation", enable_api=True
        )
        assert isinstance(result, dict)

    @patch("tools.messaging_tools.api_delete", return_value={"status": "deleted"})
    def test_delete_message_event(self, mock_delete):
        result = tools.messaging_tools.delete_message_event(message_event_id="me_001")
        assert result["status"] == "deleted"


class TestWebBookingTools:
    """Web Booking tools — mock HTTP"""

    @patch("tools.web_booking_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_web_reservations(self, mock_get):
        result = tools.web_booking_tools.get_web_reservations(shop_id="shop1")
        assert isinstance(result, dict)

    @patch("tools.web_booking_tools.api_get", return_value=MOCK_SINGLE_RESPONSE)
    def test_get_web_reservation(self, mock_get):
        result = tools.web_booking_tools.get_web_reservation(reservation_id_or_ref="ref123")
        assert isinstance(result, dict)


class TestSiteTools:
    """Site Controller tools — mock HTTP"""

    @patch("tools.site_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_get_site_shops(self, mock_get):
        result = tools.site_tools.get_site_shops()
        assert isinstance(result, dict)

    @patch("tools.site_tools.api_get", return_value=MOCK_SINGLE_RESPONSE)
    def test_get_site_shop(self, mock_get):
        result = tools.site_tools.get_site_shop(shop_id="shop1")
        assert isinstance(result, dict)


# ============================================================
# 4. Base Tool 重試邏輯測試
# ============================================================

class TestBaseTool:
    """驗證 base_tool.py 的 HTTP 輔助函式"""

    @patch("tools.base_tool.requests.get")
    def test_api_get_success(self, mock_requests_get):
        mock_resp = MagicMock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = MOCK_API_RESPONSE
        mock_resp.raise_for_status.return_value = None
        mock_requests_get.return_value = mock_resp

        from tools.base_tool import api_get
        result = api_get(get_directory_url, "shops", params={"page": 1})
        assert result == MOCK_API_RESPONSE

    @patch("tools.base_tool.requests.get")
    def test_api_get_http_error_returns_error_dict(self, mock_requests_get):
        """HTTP 錯誤時回傳 {"error": ..., "code": N}，不 raise"""
        from requests.exceptions import HTTPError
        mock_resp = MagicMock()
        mock_resp.status_code = 404
        mock_resp.raise_for_status.side_effect = HTTPError(response=mock_resp)
        mock_requests_get.return_value = mock_resp

        from tools.base_tool import api_get
        result = api_get(get_directory_url, "shops", retries=1)
        assert "error" in result
        assert result["code"] == 404

    @patch("tools.base_tool.requests.post")
    def test_api_post_success(self, mock_requests_post):
        mock_resp = MagicMock()
        mock_resp.status_code = 201
        mock_resp.json.return_value = {"id": "new_001"}
        mock_resp.raise_for_status.return_value = None
        mock_requests_post.return_value = mock_resp

        from tools.base_tool import api_post
        result = api_post(get_booking_url, "reservations", payload={"pax": 4})
        assert result["id"] == "new_001"


# ============================================================
# 5. Config / Auth 測試
# ============================================================

class TestConfig:
    """驗證 config/settings.py"""

    def test_get_headers_returns_auth_header(self):
        from config.settings import get_headers
        headers = get_headers()
        assert "AUTHORIZATION" in headers
        assert headers["Content-Type"] == "application/json"

    def test_get_headers_raises_without_api_key(self):
        """缺少 API Key 時 get_headers 必須 raise RuntimeError"""
        from config import settings
        original = settings.API_KEY
        settings.API_KEY = ""
        try:
            with pytest.raises(RuntimeError):
                settings.get_headers()
        finally:
            settings.API_KEY = original

    def test_base_url_default(self):
        assert BASE_URL == "https://api.tablecheck.com"


# ============================================================
# 6. Tool 回傳型別測試
# ============================================================

class TestToolReturnTypes:
    """所有 tool 回傳都必須是 dict"""

    @patch("tools.directory_tools.api_get", return_value=MOCK_API_RESPONSE)
    def test_search_shops_returns_dict(self, mock):
        assert isinstance(tools.directory_tools.search_shops(), dict)

    @patch("tools.booking_tools.api_post", return_value={"id": "1"})
    def test_create_blockage_returns_dict(self, mock):
        result = tools.booking_tools.create_blockage(
            shop_id="s1", start_at="2026-04-15T19:00:00", pax=2,
            seat_types=None, smoking=None, expiry_ttl=900, table_ids=None,
        )
        assert isinstance(result, dict)

    @patch("tools.crm_tools.api_delete", return_value={"status": "deleted"})
    def test_delete_customer_returns_dict(self, mock):
        assert isinstance(tools.crm_tools.delete_customer(customer_id="c1"), dict)


# ============================================================
# 7. Tool Schema 驗證
# ============================================================

class TestToolSchemas:
    """驗證 tool 的 inputSchema（必填欄位、型別）"""

    def test_create_reservation_required_fields(self):
        t = TOOL_MAP["create_reservation"]
        required = t.inputSchema.get("required", [])
        assert "blockage_id" in required
        assert "shop_id" in required
        assert "customer_first_name" in required
        assert "customer_last_name" in required

    def test_search_shops_no_required_fields(self):
        t = TOOL_MAP["search_shops"]
        required = t.inputSchema.get("required", [])
        assert len(required) == 0, "search_shops should have no required fields"

    def test_get_shop_requires_shop_id(self):
        t = TOOL_MAP["get_shop"]
        required = t.inputSchema.get("required", [])
        assert "shop_id" in required

    def test_all_tools_have_description(self):
        """每個 tool 都必須有 description"""
        for t in ALL_TOOLS:
            assert t.description, f"{t.name} missing description"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
