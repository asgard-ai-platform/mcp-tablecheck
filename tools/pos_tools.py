"""
POS 系統整合 Tools — POS V1 API
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get, api_post, api_put, api_delete
from config.settings import get_pos_url


# ============================================================
# POS 店鋪
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_pos_shops(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得 POS 餐廳列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_pos_url, "shops", params=params)


# ============================================================
# POS Journals（帳單）
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_pos_journals(
    shop_id: str = Field(description="餐廳 ID"),
    start_date: Optional[str] = Field(default=None, description="起始日期 YYYY-MM-DD"),
    end_date: Optional[str] = Field(default=None, description="結束日期 YYYY-MM-DD"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得 POS 帳單列表。"""
    params = {"page": page, "per_page": per_page}
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    return api_get(get_pos_url, "pos_journals", params=params, shop_id=shop_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_pos_journal(
    shop_id: str = Field(description="餐廳 ID"),
    receipt_num: str = Field(description="收據編號（必填）"),
    reservation_id: Optional[str] = Field(default=None, description="關聯訂位 ID"),
    subtotal_amt: Optional[float] = Field(default=None, description="小計金額"),
    tax_amt: Optional[float] = Field(default=None, description="稅金"),
    discount_amt: Optional[float] = Field(default=None, description="折扣金額"),
    service_fee_amt: Optional[float] = Field(default=None, description="服務費"),
    total_amt: Optional[float] = Field(default=None, description="總計金額"),
    settle_amt: Optional[float] = Field(default=None, description="結算金額"),
    table_names: Optional[str] = Field(default=None, description="桌號（逗號分隔）"),
) -> dict:
    """建立 POS 帳單。"""
    payload = {"receipt_num": receipt_num}
    if reservation_id:
        payload["reservation_id"] = reservation_id
    if subtotal_amt is not None:
        payload["subtotal_amt"] = subtotal_amt
    if tax_amt is not None:
        payload["tax_amt"] = tax_amt
    if discount_amt is not None:
        payload["discount_amt"] = discount_amt
    if service_fee_amt is not None:
        payload["service_fee_amt"] = service_fee_amt
    if total_amt is not None:
        payload["total_amt"] = total_amt
    if settle_amt is not None:
        payload["settle_amt"] = settle_amt
    if table_names:
        payload["table_names"] = table_names.split(",")
    return api_post(get_pos_url, "pos_journals", payload=payload, shop_id=shop_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_pos_journal(
    shop_id: str = Field(description="餐廳 ID"),
    pos_journal_id: str = Field(description="POS 帳單 ID"),
) -> dict:
    """取得 POS 帳單詳情。"""
    return api_get(get_pos_url, "pos_journal", shop_id=shop_id, pos_journal_id=pos_journal_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_pos_journal(
    shop_id: str = Field(description="餐廳 ID"),
    pos_journal_id: str = Field(description="POS 帳單 ID"),
    total_amt: Optional[float] = Field(default=None, description="更新總計金額"),
    settle_amt: Optional[float] = Field(default=None, description="更新結算金額"),
    table_names: Optional[str] = Field(default=None, description="更新桌號（逗號分隔）"),
) -> dict:
    """更新 POS 帳單。"""
    payload = {}
    if total_amt is not None:
        payload["total_amt"] = total_amt
    if settle_amt is not None:
        payload["settle_amt"] = settle_amt
    if table_names:
        payload["table_names"] = table_names.split(",")
    return api_put(get_pos_url, "pos_journal", payload=payload, shop_id=shop_id, pos_journal_id=pos_journal_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_pos_journal(
    shop_id: str = Field(description="餐廳 ID"),
    pos_journal_id: str = Field(description="POS 帳單 ID"),
) -> dict:
    """刪除 POS 帳單。"""
    return api_delete(get_pos_url, "pos_journal", shop_id=shop_id, pos_journal_id=pos_journal_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def void_pos_journal(
    shop_id: str = Field(description="餐廳 ID"),
    receipt_num: str = Field(description="要作廢的收據編號"),
) -> dict:
    """作廢 POS 帳單。"""
    payload = {"receipt_num": receipt_num}
    return api_post(get_pos_url, "pos_journals_void", payload=payload, shop_id=shop_id)


# ============================================================
# POS 訂位
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_pos_reservations(
    shop_id: str = Field(description="餐廳 ID"),
    start_date: Optional[str] = Field(default=None, description="起始日期 YYYY-MM-DD"),
    end_date: Optional[str] = Field(default=None, description="結束日期 YYYY-MM-DD"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得 POS 訂位列表。"""
    params = {"page": page, "per_page": per_page}
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    return api_get(get_pos_url, "reservations", params=params, shop_id=shop_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_pos_reservation(
    shop_id: str = Field(description="餐廳 ID"),
    reservation_id: str = Field(description="訂位 ID"),
) -> dict:
    """取得 POS 訂位詳情。"""
    return api_get(get_pos_url, "reservation", shop_id=shop_id, reservation_id=reservation_id)


# ============================================================
# POS 桌位
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_pos_tables(
    shop_id: str = Field(description="餐廳 ID"),
) -> dict:
    """取得 POS 桌位列表。"""
    return api_get(get_pos_url, "tables", shop_id=shop_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def show_table_status(
    shop_id: str = Field(description="餐廳 ID"),
    table_id: Optional[str] = Field(default=None, description="桌位 ID"),
    table_name: Optional[str] = Field(default=None, description="桌位名稱"),
    reservation_id: Optional[str] = Field(default=None, description="訂位 ID"),
) -> dict:
    """查詢桌位狀態（occupied/bill_printed/paid/cleaning/vacant）。可用桌位 ID、名稱或訂位 ID 查詢。"""
    payload = {}
    if table_id:
        payload["table_id"] = table_id
    if table_name:
        payload["table_name"] = table_name
    if reservation_id:
        payload["reservation_id"] = reservation_id
    return api_post(get_pos_url, "table_status_show", payload=payload, retries=3, shop_id=shop_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_table_status(
    shop_id: str = Field(description="餐廳 ID"),
    table_id: Optional[str] = Field(default=None, description="桌位 ID"),
    table_name: Optional[str] = Field(default=None, description="桌位名稱"),
    status: str = Field(description="新狀態：occupied, bill_printed, paid, cleaning, vacant"),
) -> dict:
    """更新桌位狀態。"""
    payload = {"status": status}
    if table_id:
        payload["table_id"] = table_id
    if table_name:
        payload["table_name"] = table_name
    return api_put(get_pos_url, "table_status_update", payload=payload, shop_id=shop_id)
