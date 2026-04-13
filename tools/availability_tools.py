"""
訂位可用性 Tools — Availability V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get
from config.settings import get_availability_url


# ============================================================
# Tool 1: search_availability — 跨餐廳搜尋可訂位時段
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def search_availability(
    pax: int = Field(description="用餐人數"),
    datetime_str: str = Field(description="期望用餐時間 ISO 8601（如 2025-01-15T19:00:00+09:00）"),
    lat: Optional[float] = Field(default=None, description="緯度"),
    lng: Optional[float] = Field(default=None, description="經度"),
    seat_types: Optional[str] = Field(default=None, description="座位類型篩選（逗號分隔：open,counter,outside,curtain,private,tatami）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好：non_smoking, smoking"),
    cuisine_id: Optional[str] = Field(default=None, description="料理類型 ID"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """跨餐廳搜尋可訂位時段，依人數、時間、地點篩選。"""
    params = {"pax": pax, "datetime": datetime_str, "page": page, "per_page": per_page}
    if lat is not None:
        params["lat"] = lat
    if lng is not None:
        params["lng"] = lng
    if seat_types:
        params["seat_types"] = seat_types
    if smoking:
        params["smoking"] = smoking
    if cuisine_id:
        params["cuisine_id"] = cuisine_id
    return api_get(get_availability_url, "shops", params=params)


# ============================================================
# Tool 2: get_shop_availability — 取得單一餐廳可用時段
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_shop_availability(
    shop_id: str = Field(description="餐廳 ID"),
    pax: int = Field(description="用餐人數"),
    datetime_str: str = Field(description="期望用餐時間 ISO 8601"),
    seat_types: Optional[str] = Field(default=None, description="座位類型（逗號分隔）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好"),
) -> dict:
    """取得單一餐廳的即時可訂位時段。"""
    params = {"pax": pax, "datetime": datetime_str}
    if seat_types:
        params["seat_types"] = seat_types
    if smoking:
        params["smoking"] = smoking
    return api_get(get_availability_url, "shop", shop_id=shop_id, params=params)


# ============================================================
# Tool 3: get_timetable — 取得餐廳時間表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_timetable(
    shop_id: str = Field(description="餐廳 ID"),
    pax: int = Field(description="用餐人數"),
    date: str = Field(description="日期 YYYY-MM-DD"),
    seat_types: Optional[str] = Field(default=None, description="座位類型（逗號分隔）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好"),
    service_category_id: Optional[str] = Field(default=None, description="服務類別 ID"),
) -> dict:
    """取得餐廳時間表 — 每日可訂位時段列表。"""
    params = {"pax": pax, "date": date}
    if seat_types:
        params["seat_types"] = seat_types
    if smoking:
        params["smoking"] = smoking
    if service_category_id:
        params["service_category_id"] = service_category_id
    return api_get(get_availability_url, "timetable", shop_id=shop_id, params=params)


# ============================================================
# Tool 4: get_calendar — 取得餐廳日曆
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_calendar(
    shop_id: str = Field(description="餐廳 ID"),
    pax: int = Field(description="用餐人數"),
    start_date: str = Field(description="起始日期 YYYY-MM-DD"),
    end_date: str = Field(description="結束日期 YYYY-MM-DD"),
    seat_types: Optional[str] = Field(default=None, description="座位類型（逗號分隔）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好"),
) -> dict:
    """取得餐廳日曆 — 日期級可訂位狀態（哪些天有空位）。"""
    params = {"pax": pax, "start_date": start_date, "end_date": end_date}
    if seat_types:
        params["seat_types"] = seat_types
    if smoking:
        params["smoking"] = smoking
    return api_get(get_availability_url, "calendar", shop_id=shop_id, params=params)


# ============================================================
# Tool 5: get_availability_tables — 取得可用桌位組合
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_availability_tables(
    shop_id: str = Field(description="餐廳 ID"),
    pax: int = Field(description="用餐人數"),
    datetime_str: str = Field(description="期望用餐時間 ISO 8601"),
    seat_types: Optional[str] = Field(default=None, description="座位類型（逗號分隔）"),
    smoking: Optional[str] = Field(default=None, description="吸菸偏好"),
) -> dict:
    """取得餐廳可用桌位 ID 與組合。"""
    params = {"pax": pax, "datetime": datetime_str}
    if seat_types:
        params["seat_types"] = seat_types
    if smoking:
        params["smoking"] = smoking
    return api_get(get_availability_url, "availability_tables", shop_id=shop_id, params=params)
