# Changelog

## 0.1.0 (2026-04-10)

### Added
- Initial release
- 84 AI-callable tools via MCP covering 10 API categories
- **Directory** (3 tools): search_shops, get_shop, get_cuisines
- **Availability** (5 tools): search/shop availability, timetable, calendar, tables
- **Booking** (10 tools): blockage CRUD, reservation CRUD, flags, shops
- **Web Booking** (2 tools): consumer reservation queries
- **CRM** (19 tools): reservations, customers, memberships, programs, shops, franchises
- **POS** (12 tools): journals CRUD, reservations, tables, table status
- **Waitlist** (6 tools): shop info, waitlist CRUD, cancel
- **Site Controller** (2 tools): site shop queries
- **Sync** (10 tools): webhooks CRUD, account, sync events
- **Messaging** (15 tools): shops, account, webhooks CRUD, configs CRUD, message events
- API Key authentication via `AUTHORIZATION` header (Pattern A — Header-based)
- `ToolAnnotations` with readOnlyHint, destructiveHint, idempotentHint, openWorldHint
- Retry with exponential backoff for GET requests
- PyPI package: `mcp-tablecheck`
