"""
Webhook 同步 Tools — Sync V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get, api_post, api_put, api_delete
from config.settings import get_sync_url


# ============================================================
# Webhook 管理
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_webhooks(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得 Webhook 列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_sync_url, "webhooks", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_webhook(
    url: str = Field(description="Webhook URL"),
    syncable_types: str = Field(description="同步類型（逗號分隔：blockage,customer,franchise,membership,membership_program,menu_category,menu_item,reservation,reservation_flag,section,shop,table）"),
    event_types: str = Field(description="事件類型（逗號分隔：created,updated,deleted）"),
    auth_type: str = Field(default="none", description="認證方式：none, basic, http, oauth2"),
    auth_config: Optional[str] = Field(default=None, description="認證設定 JSON（依 auth_type 而定）"),
) -> dict:
    """建立 Webhook。"""
    payload = {
        "url": url,
        "syncable_types": syncable_types.split(","),
        "event_types": event_types.split(","),
        "auth_type": auth_type,
    }
    if auth_config:
        import json
        try:
            payload["auth_config"] = json.loads(auth_config)
        except (json.JSONDecodeError, TypeError):
            return {"error": "Invalid auth_config JSON", "code": 400}
    return api_post(get_sync_url, "webhooks", payload=payload)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_webhook(
    webhook_id: str = Field(description="Webhook ID"),
) -> dict:
    """取得 Webhook 詳情。"""
    return api_get(get_sync_url, "webhook", webhook_id=webhook_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_webhook(
    webhook_id: str = Field(description="Webhook ID"),
    url: Optional[str] = Field(default=None, description="更新 Webhook URL"),
    syncable_types: Optional[str] = Field(default=None, description="更新同步類型（逗號分隔）"),
    event_types: Optional[str] = Field(default=None, description="更新事件類型（逗號分隔）"),
    auth_type: Optional[str] = Field(default=None, description="更新認證方式"),
) -> dict:
    """更新 Webhook 設定。"""
    payload = {}
    if url:
        payload["url"] = url
    if syncable_types:
        payload["syncable_types"] = syncable_types.split(",")
    if event_types:
        payload["event_types"] = event_types.split(",")
    if auth_type:
        payload["auth_type"] = auth_type
    return api_put(get_sync_url, "webhook", payload=payload, webhook_id=webhook_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_webhook(
    webhook_id: str = Field(description="Webhook ID"),
) -> dict:
    """刪除 Webhook。"""
    return api_delete(get_sync_url, "webhook", webhook_id=webhook_id)


# ============================================================
# 同步帳號
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_sync_account() -> dict:
    """取得同步帳號設定。"""
    return api_get(get_sync_url, "account")


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_sync_account(
    enabled: Optional[bool] = Field(default=None, description="啟用/停用同步"),
) -> dict:
    """更新同步帳號設定。"""
    payload = {}
    if enabled is not None:
        payload["enabled"] = enabled
    return api_put(get_sync_url, "account", payload=payload)


# ============================================================
# 同步事件
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_sync_events(
    syncable_type: Optional[str] = Field(default=None, description="同步類型篩選"),
    event_type: Optional[str] = Field(default=None, description="事件類型篩選"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得同步事件列表。"""
    params = {"page": page, "per_page": per_page}
    if syncable_type:
        params["syncable_type"] = syncable_type
    if event_type:
        params["event_type"] = event_type
    return api_get(get_sync_url, "sync_events", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_sync_event(
    sync_event_id: str = Field(description="同步事件 ID"),
) -> dict:
    """取得同步事件詳情。"""
    return api_get(get_sync_url, "sync_event", sync_event_id=sync_event_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_sync_event(
    sync_event_id: str = Field(description="同步事件 ID"),
) -> dict:
    """刪除同步事件（確認已處理後刪除）。"""
    return api_delete(get_sync_url, "sync_event", sync_event_id=sync_event_id)
