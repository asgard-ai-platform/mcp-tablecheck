"""TableCheck API 設定 — 單一 API Key 認證（模式 A）"""
import os
import urllib.parse

# ============================================================
# 認證：API Key via AUTHORIZATION header
# ============================================================
API_KEY = os.environ.get("TABLECHECK_API_KEY", "")
BASE_URL = os.environ.get("TABLECHECK_BASE_URL", "https://api.tablecheck.com")

# ============================================================
# API 端點 — 10 個 API 分類（Marketing V1 Beta 暫不實作）
# ============================================================

# --- Cat.1 Directory ---
DIRECTORY_ENDPOINTS = {
    "shops": "/api/directory/v1/shops",
    "shop": "/api/directory/v1/shops/{shop_id}",
    "cuisines": "/api/directory/v1/cuisines",
}

# --- Cat.2 Availability ---
AVAILABILITY_ENDPOINTS = {
    "shops": "/api/availability/v1/shops",
    "shop": "/api/availability/v1/shops/{shop_id}",
    "timetable": "/api/availability/v1/timetable/{shop_id}",
    "calendar": "/api/availability/v1/calendar/{shop_id}",
    "availability_tables": "/api/availability/v1/availability_tables/{shop_id}",
}

# --- Cat.3 Booking ---
BOOKING_ENDPOINTS = {
    "blockages": "/api/booking/v1/blockages",
    "blockage": "/api/booking/v1/blockages/{blockage_id}",
    "reservations": "/api/booking/v1/reservations",
    "reservation": "/api/booking/v1/reservations/{reservation_id}",
    "reservation_flags": "/api/booking/v1/reservation_flags",
    "shops": "/api/booking/v1/shops",
}

# --- Cat.4 Web Booking ---
WEB_BOOKING_ENDPOINTS = {
    "reservations": "/api/web_booking/v1/reservations",
    "reservation": "/api/web_booking/v1/reservations/{reservation_id_or_ref}",
}

# --- Cat.5 CRM ---
CRM_ENDPOINTS = {
    "reservations": "/api/crm/v1/reservations",
    "reservation": "/api/crm/v1/reservations/{reservation_id}",
    "reservation_flags": "/api/crm/v1/reservation_flags",
    "customers": "/api/crm/v1/customers",
    "customer": "/api/crm/v1/customers/{customer_id}",
    "customer_search": "/api/crm/v1/customer_search",
    "memberships": "/api/crm/v1/memberships",
    "membership": "/api/crm/v1/memberships/{membership_id}",
    "membership_programs": "/api/crm/v1/membership_programs",
    "shops": "/api/crm/v1/shops",
    "franchises": "/api/crm/v1/franchises",
}

# --- Cat.6 POS ---
POS_ENDPOINTS = {
    "shops": "/api/pos/v1/shops",
    "pos_journals": "/api/pos/v1/shops/{shop_id}/pos_journals",
    "pos_journal": "/api/pos/v1/shops/{shop_id}/pos_journals/{pos_journal_id}",
    "pos_journals_void": "/api/pos/v1/shops/{shop_id}/pos_journals/void",
    "reservations": "/api/pos/v1/shops/{shop_id}/reservations",
    "reservation": "/api/pos/v1/shops/{shop_id}/reservations/{reservation_id}",
    "tables": "/api/pos/v1/shops/{shop_id}/tables",
    "table_status_show": "/api/pos/v1/shops/{shop_id}/table_status/show",
    "table_status_update": "/api/pos/v1/shops/{shop_id}/table_status/update",
}

# --- Cat.7 Waitlist ---
WAITLIST_ENDPOINTS = {
    "shop": "/api/waitlist/v1/shops/{shop_id}",
    "waitlist": "/api/waitlist/v1/shops/{shop_id}/waitlist",
    "waitlist_entry": "/api/waitlist/v1/shops/{shop_id}/waitlist/{waitlist_id}",
    "waitlist_cancel": "/api/waitlist/v1/shops/{shop_id}/waitlist/{waitlist_id}/cancel",
}

# --- Cat.8 Site Controller ---
SITE_ENDPOINTS = {
    "shops": "/api/site/v1/shops",
    "shop": "/api/site/v1/shops/{shop_id}",
}

# --- Cat.9 Sync ---
SYNC_ENDPOINTS = {
    "webhooks": "/api/sync/v1/webhooks",
    "webhook": "/api/sync/v1/webhooks/{webhook_id}",
    "account": "/api/sync/v1/account",
    "sync_events": "/api/sync/v1/sync_events",
    "sync_event": "/api/sync/v1/sync_events/{sync_event_id}",
}

# --- Cat.10 Messaging ---
MESSAGING_ENDPOINTS = {
    "shops": "/api/messaging/v1/shops",
    "shop": "/api/messaging/v1/shops/{shop_id}",
    "account": "/api/messaging/v1/account",
    "webhooks": "/api/messaging/v1/webhooks",
    "webhook": "/api/messaging/v1/webhooks/{webhook_id}",
    "config": "/api/messaging/v1/configs/{message_type}",
    "message_events": "/api/messaging/v1/message_events",
    "message_event": "/api/messaging/v1/message_events/{message_event_id}",
}


def get_headers():
    """取得 API 認證 headers。缺少 API Key 時 raise RuntimeError。"""
    if not API_KEY:
        raise RuntimeError(
            "TABLECHECK_API_KEY environment variable is not set. "
            "Run: export TABLECHECK_API_KEY=your_api_key_here"
        )
    return {
        "AUTHORIZATION": API_KEY,
        "Content-Type": "application/json",
    }


def _build_url(endpoints_dict, endpoint_key, **path_params):
    """通用 URL builder，支援路徑參數替換（路徑參數會做 URL encode）"""
    path = endpoints_dict[endpoint_key]
    for k, v in path_params.items():
        path = path.replace(f"{{{k}}}", urllib.parse.quote(str(v), safe=""))
    return f"{BASE_URL}{path}"


def get_directory_url(endpoint_key, **path_params):
    return _build_url(DIRECTORY_ENDPOINTS, endpoint_key, **path_params)


def get_availability_url(endpoint_key, **path_params):
    return _build_url(AVAILABILITY_ENDPOINTS, endpoint_key, **path_params)


def get_booking_url(endpoint_key, **path_params):
    return _build_url(BOOKING_ENDPOINTS, endpoint_key, **path_params)


def get_web_booking_url(endpoint_key, **path_params):
    return _build_url(WEB_BOOKING_ENDPOINTS, endpoint_key, **path_params)


def get_crm_url(endpoint_key, **path_params):
    return _build_url(CRM_ENDPOINTS, endpoint_key, **path_params)


def get_pos_url(endpoint_key, **path_params):
    return _build_url(POS_ENDPOINTS, endpoint_key, **path_params)


def get_waitlist_url(endpoint_key, **path_params):
    return _build_url(WAITLIST_ENDPOINTS, endpoint_key, **path_params)


def get_site_url(endpoint_key, **path_params):
    return _build_url(SITE_ENDPOINTS, endpoint_key, **path_params)


def get_sync_url(endpoint_key, **path_params):
    return _build_url(SYNC_ENDPOINTS, endpoint_key, **path_params)


def get_messaging_url(endpoint_key, **path_params):
    return _build_url(MESSAGING_ENDPOINTS, endpoint_key, **path_params)
