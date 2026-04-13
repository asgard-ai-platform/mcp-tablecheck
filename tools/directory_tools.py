"""
餐廳目錄 Tools — Directory V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get
from config.settings import get_directory_url


# ============================================================
# Tool 1: search_shops — 搜尋餐廳列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def search_shops(
    lat: Optional[float] = Field(default=None, description="緯度（地理位置搜尋）"),
    lng: Optional[float] = Field(default=None, description="經度（地理位置搜尋）"),
    cuisine_id: Optional[str] = Field(default=None, description="料理類型 ID"),
    budget_dinner_min: Optional[int] = Field(default=None, description="晚餐最低預算"),
    budget_dinner_max: Optional[int] = Field(default=None, description="晚餐最高預算"),
    budget_lunch_min: Optional[int] = Field(default=None, description="午餐最低預算"),
    budget_lunch_max: Optional[int] = Field(default=None, description="午餐最高預算"),
    tags: Optional[str] = Field(default=None, description="標籤篩選（逗號分隔）"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """搜尋餐廳列表，支援地理位置、料理類型、預算篩選。"""
    params = {"page": page, "per_page": per_page}
    if lat is not None:
        params["lat"] = lat
    if lng is not None:
        params["lng"] = lng
    if cuisine_id:
        params["cuisine_id"] = cuisine_id
    if budget_dinner_min is not None:
        params["budget_dinner_min"] = budget_dinner_min
    if budget_dinner_max is not None:
        params["budget_dinner_max"] = budget_dinner_max
    if budget_lunch_min is not None:
        params["budget_lunch_min"] = budget_lunch_min
    if budget_lunch_max is not None:
        params["budget_lunch_max"] = budget_lunch_max
    if tags:
        params["tags"] = tags
    return api_get(get_directory_url, "shops", params=params)


# ============================================================
# Tool 2: get_shop — 取得單一餐廳詳情
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_shop(
    shop_id: str = Field(description="餐廳 ID"),
) -> dict:
    """取得單一餐廳詳細資訊，含照片、地址、營業時間等。"""
    return api_get(get_directory_url, "shop", shop_id=shop_id)


# ============================================================
# Tool 3: get_cuisines — 取得料理類型列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_cuisines() -> dict:
    """取得所有料理類型列表。"""
    return api_get(get_directory_url, "cuisines")
