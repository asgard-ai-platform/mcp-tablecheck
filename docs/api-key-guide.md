# TableCheck API Key 取得指南

> 來源：[TableCheck API 官方文件](https://tablecheck.atlassian.net/wiki/spaces/API/overview?homepageId=43909423)  
> 更新日期：2026-04-10

---

## 1. 取得方式

TableCheck API Key（`secret_key`）**無法自助申請**，必須透過電子郵件向 TableCheck API 團隊申請。

- **申請信箱**：[api@tablecheck.com](mailto:api@tablecheck.com)
- **生產環境支援**：[support@tablecheck.com](mailto:support@tablecheck.com)（請 CC api@tablecheck.com）

審核通過後，TableCheck 會透過 [API Portal](https://customer-api-portal.vercel.app/) 發放憑證。

---

## 2. 身份限制

- **逐案審核制（Case-by-case）**：每份申請由 TableCheck API 團隊人工審核，保留無理由拒絕的權利。
- **Booking v1 限制**：僅限**第一方使用者**（餐廳營運方或其整合夥伴）才能存取，第三方 OTA 無法取得。
- **費用**：可能依用途收費，定價在申請流程中另行提供。
- **金鑰保密義務**：`secret_key` 嚴禁提交至版控（source control），洩漏時須立即聯繫 API 團隊換發新金鑰。

---

## 3. 使用方法

取得 `secret_key` 後，將其設置於每個 HTTP 請求的 `Authorization` header：

```
Authorization: <your_secret_key>
Content-Type: application/json
Accept: application/json
```

### 環境設定

| 環境 | Root URL |
|------|----------|
| Production | `https://api.tablecheck.com/api/` |

> TableCheck 僅提供 Production 環境。如需開發測試用的獨立帳號，可向 API 團隊申請建立 "Test" 及 "Live" 帳號。

### MCP Server 環境變數

```bash
export TABLECHECK_API_KEY="your_secret_key_here"
```

---

## 4. 取得步驟

### Step 1 — 發送申請郵件

寄信至 [api@tablecheck.com](mailto:api@tablecheck.com)，內容範本：

```
To: api@tablecheck.com
Subject: Request for TableCheck API Access: [公司名稱]

Hello TableCheck team,

I'm [姓名], [職稱] at [公司名稱],
and we are requesting API access for [所需 API 元件列表，如 Directory, Availability, CRM, POS 等].

We build [一句話描述你的產品/系統] and would like to integrate with TableCheck.

Our designated contact email is [指定聯絡 Email].
```

### Step 2 — 取得 API Portal 存取權

審核通過後，指定聯絡人會收到 [API Portal](https://customer-api-portal.vercel.app/) 的登入邀請信。

### Step 3 — 在 API Portal 完成申請資料

登入 API Portal 後需填寫：

1. **系統名稱**（System Name）
2. **系統描述**（System Description）
3. **指定聯絡 Email**
4. **選擇需要的 API 元件**（Directory、Availability、Booking、CRM、POS 等）
5. **API 使用說明與整合架構圖**
6. **預估每月請求數**：
   - a. 初期上線階段
   - b. 所有使用者上線後
7. **閱讀並同意以下文件**：
   - TableCheck API Change Policy
   - HTTPS & TLS Support
   - Rate Limits & Cutoff
   - IP Address Whitelisting
8. **同意 TableCheck API Terms of Service**

### Step 4 — 取得測試憑證

申請通過後：
- 在 API Portal 中取得**測試環境**的 `secret_key`
- 開始整合開發與測試

### Step 5 — 申請生產環境憑證

測試完成後，透過 Email 通知 TableCheck 團隊準備上線：
- TableCheck 會驗證你的整合（integration validation）
- 驗證通過後發放**生產環境** `secret_key`

---

## 注意事項

- 所有請求必須使用 **HTTPS**（port 443），HTTP 請求會收到 3xx 重定向
- 舊 URL `https://api.tablesolution.com/ts_api/` 將於 **2026 年 6 月 3 日**開始回傳 308 重定向，**2026 年 10 月**永久停用
- 新 URL 統一使用 `https://api.tablecheck.com/api/`
- 如需新增帳號聯絡人，請聯繫 [api@tablecheck.com](mailto:api@tablecheck.com)
