"""
訂位管理 Tools — Booking V1 API

工作流程：Create Blockage → Create Reservation（blockage_id 連結）
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get, api_post, api_put, api_delete
from config.settings import get_booking_url


# ============================================================
# Tool 1: create_blockage — 建立訂位鎖位
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_blockage(
    shop_id: str = Field(description="餐廳 ID"),
    start_at: str = Field(description="訂位開始時間 ISO 8601"),
    pax: int = Field(description="用餐人數"),
    seat_types: Optional[str] = Field(default=None, description="座位類型（逗號分隔：open,counter,outside,curtain,private,tatami）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好：non_smoking, smoking"),
    expiry_ttl: int = Field(default=900, ge=59, le=86401, description="鎖位過期秒數（59-86401）"),
    table_ids: Optional[str] = Field(default=None, description="指定桌位 ID（逗號分隔）"),
) -> dict:
    """建立訂位鎖位（Blockage）— 預留座位。建立成功後用 blockage_id 建立訂位。"""
    payload = {
        "shop_id": shop_id,
        "start_at": start_at,
        "pax": pax,
        "expiry_ttl": expiry_ttl,
    }
    if seat_types:
        payload["seat_types"] = seat_types.split(",")
    if smoking:
        payload["smoking"] = smoking
    if table_ids:
        payload["table_ids"] = table_ids.split(",")
    return api_post(get_booking_url, "blockages", payload=payload)


# ============================================================
# Tool 2: update_blockage — 更新訂位鎖位
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_blockage(
    blockage_id: str = Field(description="鎖位 ID"),
    start_at: Optional[str] = Field(default=None, description="更新訂位開始時間 ISO 8601"),
    pax: Optional[int] = Field(default=None, description="更新用餐人數"),
    expiry_ttl: Optional[int] = Field(default=None, ge=59, le=86401, description="更新過期秒數"),
) -> dict:
    """更新訂位鎖位資訊。"""
    payload = {}
    if start_at:
        payload["start_at"] = start_at
    if pax is not None:
        payload["pax"] = pax
    if expiry_ttl is not None:
        payload["expiry_ttl"] = expiry_ttl
    return api_put(get_booking_url, "blockage", payload=payload, blockage_id=blockage_id)


# ============================================================
# Tool 3: delete_blockage — 刪除訂位鎖位
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_blockage(
    blockage_id: str = Field(description="鎖位 ID"),
) -> dict:
    """刪除訂位鎖位，釋放預留座位。"""
    return api_delete(get_booking_url, "blockage", blockage_id=blockage_id)


# ============================================================
# Tool 4: get_reservations — 取得訂位列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_reservations(
    shop_id: Optional[str] = Field(default=None, description="餐廳 ID 篩選"),
    start_date: Optional[str] = Field(default=None, description="起始日期 YYYY-MM-DD"),
    end_date: Optional[str] = Field(default=None, description="結束日期 YYYY-MM-DD"),
    status: Optional[str] = Field(default=None, description="訂位狀態：tentative,pending,request,accepted,confirmed,attended,cancelled,noshow,rejected"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得訂位列表，支援餐廳、日期、狀態篩選。"""
    params = {"page": page, "per_page": per_page}
    if shop_id:
        params["shop_id"] = shop_id
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    if status:
        params["status"] = status
    return api_get(get_booking_url, "reservations", params=params)


# ============================================================
# Tool 5: get_reservation — 取得單一訂位詳情
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_reservation(
    reservation_id: str = Field(description="訂位 ID"),
) -> dict:
    """取得單一訂位詳情。"""
    return api_get(get_booking_url, "reservation", reservation_id=reservation_id)


# ============================================================
# Tool 6: create_reservation — 建立新訂位
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_reservation(
    blockage_id: str = Field(description="鎖位 ID（先呼叫 create_blockage 取得）"),
    shop_id: str = Field(description="餐廳 ID"),
    start_at: str = Field(description="訂位時間 ISO 8601"),
    pax: int = Field(description="用餐人數"),
    customer_first_name: str = Field(description="顧客名"),
    customer_last_name: str = Field(description="顧客姓"),
    customer_email: Optional[str] = Field(default=None, description="顧客 Email"),
    customer_phone: Optional[str] = Field(default=None, description="顧客電話（E.164 格式，如 +886912345678）"),
    customer_phone_country_code: Optional[str] = Field(default=None, description="電話國碼（如 TW, JP）"),
    seat_types: Optional[str] = Field(default=None, description="座位類型（逗號分隔）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好"),
    note: Optional[str] = Field(default=None, description="訂位備註"),
    purpose: Optional[str] = Field(default=None, description="用餐目的：birthday, group, business, family, date, event 等"),
) -> dict:
    """建立新訂位。需先呼叫 create_blockage 取得 blockage_id。⚠️ 包含顧客 PII 資料。"""
    payload = {
        "blockage_id": blockage_id,
        "shop_id": shop_id,
        "start_at": start_at,
        "pax": pax,
        "customer": {
            "first_name": customer_first_name,
            "last_name": customer_last_name,
        },
    }
    if customer_email:
        payload["customer"]["email"] = customer_email
    if customer_phone:
        payload["customer"]["phone"] = customer_phone
    if customer_phone_country_code:
        payload["customer"]["phone_country_code"] = customer_phone_country_code
    if seat_types:
        payload["seat_types"] = seat_types.split(",")
    if smoking:
        payload["smoking"] = smoking
    if note:
        payload["note"] = note
    if purpose:
        payload["purpose"] = purpose
    return api_post(get_booking_url, "reservations", payload=payload)


# ============================================================
# Tool 7: update_reservation — 更新訂位
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_reservation(
    reservation_id: str = Field(description="訂位 ID"),
    pax: Optional[int] = Field(default=None, description="更新用餐人數"),
    start_at: Optional[str] = Field(default=None, description="更新訂位時間 ISO 8601"),
    status: Optional[str] = Field(default=None, description="更新狀態：accepted, confirmed, cancelled, noshow 等"),
    note: Optional[str] = Field(default=None, description="更新備註"),
) -> dict:
    """更新訂位資訊。"""
    payload = {}
    if pax is not None:
        payload["pax"] = pax
    if start_at:
        payload["start_at"] = start_at
    if status:
        payload["status"] = status
    if note:
        payload["note"] = note
    return api_put(get_booking_url, "reservation", payload=payload, reservation_id=reservation_id)


# ============================================================
# Tool 8: cancel_reservation — 取消訂位
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def cancel_reservation(
    reservation_id: str = Field(description="訂位 ID"),
) -> dict:
    """取消訂位。"""
    return api_delete(get_booking_url, "reservation", reservation_id=reservation_id)


# ============================================================
# Tool 9: get_reservation_flags — 取得訂位標記列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_reservation_flags() -> dict:
    """取得訂位標記列表（如 VIP、生日等自訂標記）。"""
    return api_get(get_booking_url, "reservation_flags")


# ============================================================
# Tool 10: get_booking_shops — 取得可訂位餐廳列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_booking_shops(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得可訂位的餐廳列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_booking_url, "shops", params=params)
