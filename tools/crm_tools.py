"""
顧客關係管理 Tools — CRM V1 API

包含顧客、訂位、會員、連鎖品牌管理。
⚠️ 顧客相關 tool 包含 PII 資料（姓名、電話、Email、地址等）。
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from typing import Optional
from pydantic import Field

from mcp.types import ToolAnnotations
from app import mcp
from tools.base_tool import api_get, api_post, api_put, api_delete
from config.settings import get_crm_url


# ============================================================
# CRM 訂位 Tools
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_crm_reservations(
    shop_id: Optional[str] = Field(default=None, description="餐廳 ID 篩選"),
    start_date: Optional[str] = Field(default=None, description="起始日期 YYYY-MM-DD"),
    end_date: Optional[str] = Field(default=None, description="結束日期 YYYY-MM-DD"),
    status: Optional[str] = Field(default=None, description="訂位狀態篩選"),
    customer_id: Optional[str] = Field(default=None, description="顧客 ID 篩選"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得 CRM 訂位列表（含 POS 消費紀錄）。"""
    params = {"page": page, "per_page": per_page}
    if shop_id:
        params["shop_id"] = shop_id
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    if status:
        params["status"] = status
    if customer_id:
        params["customer_id"] = customer_id
    return api_get(get_crm_url, "reservations", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_crm_reservation(
    shop_id: str = Field(description="餐廳 ID"),
    start_at: str = Field(description="訂位時間 ISO 8601"),
    pax: int = Field(description="用餐人數"),
    customer_id: Optional[str] = Field(default=None, description="現有顧客 ID"),
    customer_first_name: Optional[str] = Field(default=None, description="顧客名"),
    customer_last_name: Optional[str] = Field(default=None, description="顧客姓"),
    customer_email: Optional[str] = Field(default=None, description="顧客 Email"),
    customer_phone: Optional[str] = Field(default=None, description="顧客電話"),
    status: Optional[str] = Field(default=None, description="初始狀態"),
    note: Optional[str] = Field(default=None, description="備註"),
) -> dict:
    """透過 CRM 建立訂位。⚠️ 包含顧客 PII 資料。"""
    payload = {
        "shop_id": shop_id,
        "start_at": start_at,
        "pax": pax,
    }
    if customer_id:
        payload["customer_id"] = customer_id
    else:
        customer = {}
        if customer_first_name:
            customer["first_name"] = customer_first_name
        if customer_last_name:
            customer["last_name"] = customer_last_name
        if customer_email:
            customer["email"] = customer_email
        if customer_phone:
            customer["phone"] = customer_phone
        if customer:
            payload["customer"] = customer
    if status:
        payload["status"] = status
    if note:
        payload["note"] = note
    return api_post(get_crm_url, "reservations", payload=payload)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_crm_reservation(
    reservation_id: str = Field(description="訂位 ID"),
) -> dict:
    """取得 CRM 訂位詳情（含 POS 消費紀錄、顧客資訊）。"""
    return api_get(get_crm_url, "reservation", reservation_id=reservation_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_crm_reservation(
    reservation_id: str = Field(description="訂位 ID"),
    pax: Optional[int] = Field(default=None, description="更新用餐人數"),
    start_at: Optional[str] = Field(default=None, description="更新訂位時間"),
    status: Optional[str] = Field(default=None, description="更新狀態"),
    note: Optional[str] = Field(default=None, description="更新備註"),
) -> dict:
    """更新 CRM 訂位資訊。"""
    payload = {}
    if pax is not None:
        payload["pax"] = pax
    if start_at:
        payload["start_at"] = start_at
    if status:
        payload["status"] = status
    if note:
        payload["note"] = note
    return api_put(get_crm_url, "reservation", payload=payload, reservation_id=reservation_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_crm_reservation_flags() -> dict:
    """取得 CRM 訂位標記列表。"""
    return api_get(get_crm_url, "reservation_flags")


# ============================================================
# CRM 顧客 Tools
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_customers(
    shop_id: Optional[str] = Field(default=None, description="餐廳 ID 篩選"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得顧客列表。⚠️ 回傳包含 PII 資料。"""
    params = {"page": page, "per_page": per_page}
    if shop_id:
        params["shop_id"] = shop_id
    return api_get(get_crm_url, "customers", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_customer(
    first_name: str = Field(description="顧客名"),
    last_name: str = Field(description="顧客姓"),
    email: Optional[str] = Field(default=None, description="Email"),
    phone: Optional[str] = Field(default=None, description="電話（E.164 格式）"),
    phone_country_code: Optional[str] = Field(default=None, description="電話國碼"),
    tags: Optional[str] = Field(default=None, description="標籤（逗號分隔：vip1,vip2,vip3,blacklist,caution）"),
    note: Optional[str] = Field(default=None, description="備註"),
) -> dict:
    """建立新顧客。⚠️ 包含 PII 資料。"""
    payload = {"first_name": first_name, "last_name": last_name}
    if email:
        payload["email"] = email
    if phone:
        payload["phone"] = phone
    if phone_country_code:
        payload["phone_country_code"] = phone_country_code
    if tags:
        payload["tags"] = tags.split(",")
    if note:
        payload["note"] = note
    return api_post(get_crm_url, "customers", payload=payload)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_customer(
    customer_id: str = Field(description="顧客 ID"),
) -> dict:
    """取得顧客詳情（含來店歷史、喜好、過敏等）。⚠️ 包含 PII 資料。"""
    return api_get(get_crm_url, "customer", customer_id=customer_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_customer(
    customer_id: str = Field(description="顧客 ID"),
    first_name: Optional[str] = Field(default=None, description="更新名"),
    last_name: Optional[str] = Field(default=None, description="更新姓"),
    email: Optional[str] = Field(default=None, description="更新 Email"),
    phone: Optional[str] = Field(default=None, description="更新電話"),
    tags: Optional[str] = Field(default=None, description="更新標籤（逗號分隔）"),
    note: Optional[str] = Field(default=None, description="更新備註"),
) -> dict:
    """更新顧客資料。⚠️ 包含 PII 資料。"""
    payload = {}
    if first_name:
        payload["first_name"] = first_name
    if last_name:
        payload["last_name"] = last_name
    if email:
        payload["email"] = email
    if phone:
        payload["phone"] = phone
    if tags:
        payload["tags"] = tags.split(",")
    if note:
        payload["note"] = note
    return api_put(get_crm_url, "customer", payload=payload, customer_id=customer_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_customer(
    customer_id: str = Field(description="顧客 ID"),
) -> dict:
    """刪除顧客。"""
    return api_delete(get_crm_url, "customer", customer_id=customer_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def search_customers(
    query: Optional[str] = Field(default=None, description="搜尋關鍵字（姓名、Email、電話）"),
    shop_id: Optional[str] = Field(default=None, description="餐廳 ID 篩選"),
    tags: Optional[str] = Field(default=None, description="標籤篩選（逗號分隔）"),
    has_reservation_after: Optional[str] = Field(default=None, description="有訂位紀錄在此日期之後 YYYY-MM-DD"),
    has_reservation_before: Optional[str] = Field(default=None, description="有訂位紀錄在此日期之前 YYYY-MM-DD"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """進階搜尋顧客 — 支援訂位歷史、標籤、POS 消費篩選。⚠️ 回傳包含 PII 資料。"""
    payload = {"page": page, "per_page": per_page}
    if query:
        payload["query"] = query
    if shop_id:
        payload["shop_id"] = shop_id
    if tags:
        payload["tags"] = tags.split(",")
    if has_reservation_after:
        payload["has_reservation_after"] = has_reservation_after
    if has_reservation_before:
        payload["has_reservation_before"] = has_reservation_before
    return api_post(get_crm_url, "customer_search", payload=payload, retries=3)


# ============================================================
# CRM 會員 Tools
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_memberships(
    customer_id: Optional[str] = Field(default=None, description="顧客 ID 篩選"),
    program_id: Optional[str] = Field(default=None, description="會員計畫 ID 篩選"),
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得會員資格列表。"""
    params = {"page": page, "per_page": per_page}
    if customer_id:
        params["customer_id"] = customer_id
    if program_id:
        params["program_id"] = program_id
    return api_get(get_crm_url, "memberships", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True))
def create_membership(
    customer_id: str = Field(description="顧客 ID"),
    membership_program_id: str = Field(description="會員計畫 ID"),
    membership_number: Optional[str] = Field(default=None, description="會員編號"),
) -> dict:
    """建立會員資格。"""
    payload = {
        "customer_id": customer_id,
        "membership_program_id": membership_program_id,
    }
    if membership_number:
        payload["membership_number"] = membership_number
    return api_post(get_crm_url, "memberships", payload=payload)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_membership(
    membership_id: str = Field(description="會員資格 ID"),
) -> dict:
    """取得會員資格詳情。"""
    return api_get(get_crm_url, "membership", membership_id=membership_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=True))
def update_membership(
    membership_id: str = Field(description="會員資格 ID"),
    membership_number: Optional[str] = Field(default=None, description="更新會員編號"),
) -> dict:
    """更新會員資格。"""
    payload = {}
    if membership_number:
        payload["membership_number"] = membership_number
    return api_put(get_crm_url, "membership", payload=payload, membership_id=membership_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=True))
def delete_membership(
    membership_id: str = Field(description="會員資格 ID"),
) -> dict:
    """刪除會員資格。"""
    return api_delete(get_crm_url, "membership", membership_id=membership_id)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_membership_programs(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得會員計畫列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_crm_url, "membership_programs", params=params)


# ============================================================
# CRM 餐廳/品牌 Tools
# ============================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_crm_shops(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得 CRM 餐廳列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_crm_url, "shops", params=params)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_franchises(
    page: int = Field(default=1, ge=1, description="頁碼"),
    per_page: int = Field(default=50, ge=1, le=100, description="每頁筆數"),
) -> dict:
    """取得連鎖品牌列表。"""
    params = {"page": page, "per_page": per_page}
    return api_get(get_crm_url, "franchises", params=params)
