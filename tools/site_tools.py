"""
店鋪設定 Tools — Site Controller V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get
from config.settings import get_site_url


# ============================================================
# Tool 1: get_site_shops — 取得店鋪設定列表
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_site_shops(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得店鋪設定列表（含營業時間、桌位配置概要）。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_site_url, "shops", params=params)


# ============================================================
# Tool 2: get_site_shop — 取得單一店鋪詳細設定
# ============================================================
@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_site_shop(
    shop_id: str = Field(description="餐廳 ID"),
) -> dict:
    """取得單一店鋪詳細設定（營業時間規則、樓層平面圖、桌位配置、翻桌設定）。"""
    return api_get(get_site_url, "shop", shop_id=shop_id)
