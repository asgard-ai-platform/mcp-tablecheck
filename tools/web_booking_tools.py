"""
消費者訂位查詢 Tools — Web Booking V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get
from config.settings import get_web_booking_url


# ============================================================
# Tool 1: get_web_reservations — 取得消費者端訂位列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_web_reservations(
    shop_id: Optional[str] = Field(default=None, description="餐廳 ID 篩選"),
    start_date: Optional[str] = Field(default=None, description="起始日期 YYYY-MM-DD"),
    end_date: Optional[str] = Field(default=None, description="結束日期 YYYY-MM-DD"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得消費者端訂位列表，含付款資訊。"""
    params = {"page": page, "per_page": per_page}
    if shop_id:
        params["shop_id"] = shop_id
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    return api_get(get_web_booking_url, "reservations", params=params)


# ============================================================
# Tool 2: get_web_reservation — 取得消費者端訂位詳情
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_web_reservation(
    reservation_id_or_ref: str = Field(description="訂位 ID 或參考編號"),
) -> dict:
    """取得消費者端訂位詳情（支援 ID 或參考編號查詢），含付款金額。"""
    return api_get(get_web_booking_url, "reservation", reservation_id_or_ref=reservation_id_or_ref)
