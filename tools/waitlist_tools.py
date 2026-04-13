"""
候位管理 Tools — Waitlist V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get, api_post, api_put
from config.settings import get_waitlist_url


# ============================================================
# Tool 1: get_waitlist_shop — 取得候位設定
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_waitlist_shop(
    shop_id: str = Field(description="餐廳 ID"),
) -> dict:
    """取得餐廳候位設定（是否啟用候位、呼叫方式等）。"""
    return api_get(get_waitlist_url, "shop", shop_id=shop_id)


# ============================================================
# Tool 2: get_waitlist — 取得候位列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_waitlist(
    shop_id: str = Field(description="餐廳 ID"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得餐廳候位列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_waitlist_url, "waitlist", params=params, shop_id=shop_id)


# ============================================================
# Tool 3: create_waitlist_entry — 建立候位登記
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_waitlist_entry(
    shop_id: str = Field(description="餐廳 ID"),
    pax: int = Field(description="用餐人數"),
    customer_first_name: Optional[str] = Field(default=None, description="顧客名"),
    customer_last_name: Optional[str] = Field(default=None, description="顧客姓"),
    customer_phone: Optional[str] = Field(default=None, description="顧客電話"),
    seat_types: Optional[str] = Field(default=None, description="座位類型偏好（逗號分隔）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好"),
    note: Optional[str] = Field(default=None, description="備註"),
) -> dict:
    """建立候位登記。⚠️ 包含顧客 PII 資料。"""
    payload = {"pax": pax}
    customer = {}
    if customer_first_name:
        customer["first_name"] = customer_first_name
    if customer_last_name:
        customer["last_name"] = customer_last_name
    if customer_phone:
        customer["phone"] = customer_phone
    if customer:
        payload["customer"] = customer
    if seat_types:
        payload["seat_types"] = seat_types.split(",")
    if smoking:
        payload["smoking"] = smoking
    if note:
        payload["note"] = note
    return api_post(get_waitlist_url, "waitlist", payload=payload, shop_id=shop_id)


# ============================================================
# Tool 4: get_waitlist_entry — 取得候位登記詳情
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_waitlist_entry(
    shop_id: str = Field(description="餐廳 ID"),
    waitlist_id: str = Field(description="候位 ID"),
) -> dict:
    """取得候位登記詳情。"""
    return api_get(get_waitlist_url, "waitlist_entry", shop_id=shop_id, waitlist_id=waitlist_id)


# ============================================================
# Tool 5: update_waitlist_entry — 更新候位登記
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_waitlist_entry(
    shop_id: str = Field(description="餐廳 ID"),
    waitlist_id: str = Field(description="候位 ID"),
    pax: Optional[int] = Field(default=None, description="更新人數"),
    note: Optional[str] = Field(default=None, description="更新備註"),
) -> dict:
    """更新候位登記。"""
    payload = {}
    if pax is not None:
        payload["pax"] = pax
    if note:
        payload["note"] = note
    return api_put(get_waitlist_url, "waitlist_entry", payload=payload, shop_id=shop_id, waitlist_id=waitlist_id)


# ============================================================
# Tool 6: cancel_waitlist_entry — 取消候位登記
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def cancel_waitlist_entry(
    shop_id: str = Field(description="餐廳 ID"),
    waitlist_id: str = Field(description="候位 ID"),
) -> dict:
    """取消候位登記。"""
    return api_put(get_waitlist_url, "waitlist_cancel", payload={}, shop_id=shop_id, waitlist_id=waitlist_id)
