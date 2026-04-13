"""
訊息通知 Tools — Messaging V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get, api_post, api_put, api_delete
from config.settings import get_messaging_url


# ============================================================
# 餐廳與帳號
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_messaging_shops(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得訊息通知餐廳列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_messaging_url, "shops", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_messaging_shop(
    shop_id: str = Field(description="餐廳 ID"),
) -> dict:
    """取得餐廳訊息通知設定。"""
    return api_get(get_messaging_url, "shop", shop_id=shop_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_messaging_account() -> dict:
    """取得訊息通知帳號設定。"""
    return api_get(get_messaging_url, "account")


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_messaging_account(
    enabled: Optional[bool] = Field(default=None, description="啟用/停用訊息通知"),
) -> dict:
    """更新訊息通知帳號設定。"""
    payload = {}
    if enabled is not None:
        payload["enabled"] = enabled
    return api_put(get_messaging_url, "account", payload=payload)


# ============================================================
# Webhook 管理
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_messaging_webhooks(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得訊息 Webhook 列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_messaging_url, "webhooks", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_messaging_webhook(
    url: str = Field(description="Webhook URL"),
) -> dict:
    """建立訊息 Webhook。"""
    payload = {"url": url}
    return api_post(get_messaging_url, "webhooks", payload=payload)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_messaging_webhook(
    webhook_id: str = Field(description="Webhook ID"),
) -> dict:
    """取得訊息 Webhook 詳情。"""
    return api_get(get_messaging_url, "webhook", webhook_id=webhook_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_messaging_webhook(
    webhook_id: str = Field(description="Webhook ID"),
    url: Optional[str] = Field(default=None, description="更新 Webhook URL"),
) -> dict:
    """更新訊息 Webhook。"""
    payload = {}
    if url:
        payload["url"] = url
    return api_put(get_messaging_url, "webhook", payload=payload, webhook_id=webhook_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_messaging_webhook(
    webhook_id: str = Field(description="Webhook ID"),
) -> dict:
    """刪除訊息 Webhook。"""
    return api_delete(get_messaging_url, "webhook", webhook_id=webhook_id)


# ============================================================
# 訊息類型設定
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_message_config(
    message_type: str = Field(description="訊息類型（如 booking_confirmation, reservation_reminder 等）"),
) -> dict:
    """取得特定訊息類型的設定（API/簡訊/Email 開關）。"""
    return api_get(get_messaging_url, "config", message_type=message_type)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_message_config(
    message_type: str = Field(description="訊息類型"),
    enable_api: Optional[bool] = Field(default=None, description="啟用 API 通知"),
    enable_app_texts: Optional[bool] = Field(default=None, description="啟用簡訊通知"),
    enable_app_mails: Optional[bool] = Field(default=None, description="啟用 Email 通知"),
) -> dict:
    """更新訊息類型設定。"""
    payload = {}
    if enable_api is not None:
        payload["enable_api"] = enable_api
    if enable_app_texts is not None:
        payload["enable_app_texts"] = enable_app_texts
    if enable_app_mails is not None:
        payload["enable_app_mails"] = enable_app_mails
    return api_put(get_messaging_url, "config", payload=payload, message_type=message_type)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_message_config(
    message_type: str = Field(description="訊息類型"),
) -> dict:
    """刪除訊息類型設定（恢復預設行為）。"""
    return api_delete(get_messaging_url, "config", message_type=message_type)


# ============================================================
# 訊息事件
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_message_events(
    message_type: Optional[str] = Field(default=None, description="訊息類型篩選"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得訊息事件列表。"""
    params = {"page": page, "per_page": per_page}
    if message_type:
        params["message_type"] = message_type
    return api_get(get_messaging_url, "message_events", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_message_event(
    message_event_id: str = Field(description="訊息事件 ID"),
) -> dict:
    """取得訊息事件詳情（含完整訂位/顧客/付款資訊）。"""
    return api_get(get_messaging_url, "message_event", message_event_id=message_event_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_message_event(
    message_event_id: str = Field(description="訊息事件 ID"),
) -> dict:
    """刪除訊息事件。"""
    return api_delete(get_messaging_url, "message_event", message_event_id=message_event_id)
