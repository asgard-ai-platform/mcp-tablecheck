# MCP TableCheck

[![Python](https://img.shields.io/pypi/pyversions/mcp-tablecheck)](https://pypi.org/project/mcp-tablecheck/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

Model Context Protocol server for [TableCheck](https://www.tablecheck.com/) — a global restaurant reservation management platform. Exposes 84 API endpoints as AI-callable tools.

[繁體中文](README.zh-TW.md)

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## Features

- **84 tools** across 10 API categories — directory, availability, booking, CRM, POS, waitlist, messaging, and more
- **Single API Key auth** — simple `AUTHORIZATION` header for all endpoints
- **ToolAnnotations** — readOnlyHint, destructiveHint, idempotentHint, openWorldHint per tool
- **Retry with backoff** — automatic retry for transient failures
- **stdio JSON-RPC 2.0** — standard MCP transport

## Tools

### Directory (3 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `search_shops` | GET | Search restaurants by location, cuisine, budget |
| `get_shop` | GET | Get restaurant details by ID |
| `get_cuisines` | GET | List all cuisine types |

### Availability (5 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `search_availability` | GET | Search available restaurants |
| `get_shop_availability` | GET | Get availability for a specific shop |
| `get_timetable` | GET | Get shop timetable |
| `get_calendar` | GET | Get shop calendar |
| `get_availability_tables` | GET | Get available tables |

### Booking (10 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `create_blockage` | POST | Create a time blockage |
| `update_blockage` | PUT | Update a blockage |
| `delete_blockage` | DELETE | Delete a blockage |
| `get_reservations` | GET | List reservations |
| `get_reservation` | GET | Get reservation details |
| `create_reservation` | POST | Create a reservation |
| `update_reservation` | PUT | Update a reservation |
| `cancel_reservation` | DELETE | Cancel a reservation |
| `get_reservation_flags` | GET | Get reservation flags |
| `get_booking_shops` | GET | List booking shops |

### Web Booking (2 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_web_reservations` | GET | List consumer web reservations |
| `get_web_reservation` | GET | Get web reservation by ID or reference |

### CRM (19 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_crm_reservations` | GET | List CRM reservations |
| `create_crm_reservation` | POST | Create CRM reservation |
| `get_crm_reservation` | GET | Get CRM reservation details |
| `update_crm_reservation` | PUT | Update CRM reservation |
| `get_crm_reservation_flags` | GET | Get CRM reservation flags |
| `get_customers` | GET | List customers |
| `create_customer` | POST | Create customer |
| `get_customer` | GET | Get customer details |
| `update_customer` | PUT | Update customer |
| `delete_customer` | DELETE | Delete customer |
| `search_customers` | POST | Search customers by criteria |
| `get_memberships` | GET | List memberships |
| `create_membership` | POST | Create membership |
| `get_membership` | GET | Get membership details |
| `update_membership` | PUT | Update membership |
| `delete_membership` | DELETE | Delete membership |
| `get_membership_programs` | GET | List membership programs |
| `get_crm_shops` | GET | List CRM shops |
| `get_franchises` | GET | List franchises |

### POS (12 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_pos_shops` | GET | List POS shops |
| `get_pos_journals` | GET | List POS journals |
| `create_pos_journal` | POST | Create POS journal |
| `get_pos_journal` | GET | Get POS journal details |
| `update_pos_journal` | PUT | Update POS journal |
| `delete_pos_journal` | DELETE | Delete POS journal |
| `void_pos_journal` | POST | Void a POS journal |
| `get_pos_reservations` | GET | List POS reservations |
| `get_pos_reservation` | GET | Get POS reservation details |
| `get_pos_tables` | GET | List POS tables |
| `show_table_status` | POST | Show table status |
| `update_table_status` | PUT | Update table status |

### Waitlist (6 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_waitlist_shop` | GET | Get waitlist shop info |
| `get_waitlist` | GET | List waitlist entries |
| `create_waitlist_entry` | POST | Create waitlist entry |
| `get_waitlist_entry` | GET | Get waitlist entry details |
| `update_waitlist_entry` | PUT | Update waitlist entry |
| `cancel_waitlist_entry` | PUT | Cancel waitlist entry |

### Site Controller (2 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_site_shops` | GET | List site shops |
| `get_site_shop` | GET | Get site shop details |

### Sync (10 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_webhooks` | GET | List webhooks |
| `create_webhook` | POST | Create webhook |
| `get_webhook` | GET | Get webhook details |
| `update_webhook` | PUT | Update webhook |
| `delete_webhook` | DELETE | Delete webhook |
| `get_sync_account` | GET | Get sync account |
| `update_sync_account` | PUT | Update sync account |
| `get_sync_events` | GET | List sync events |
| `get_sync_event` | GET | Get sync event details |
| `delete_sync_event` | DELETE | Delete sync event |

### Messaging (15 tools)

| Tool | Method | Description |
|------|--------|-------------|
| `get_messaging_shops` | GET | List messaging shops |
| `get_messaging_shop` | GET | Get messaging shop details |
| `get_messaging_account` | GET | Get messaging account |
| `update_messaging_account` | PUT | Update messaging account |
| `get_messaging_webhooks` | GET | List messaging webhooks |
| `create_messaging_webhook` | POST | Create messaging webhook |
| `get_messaging_webhook` | GET | Get messaging webhook details |
| `update_messaging_webhook` | PUT | Update messaging webhook |
| `delete_messaging_webhook` | DELETE | Delete messaging webhook |
| `get_message_config` | GET | Get message config |
| `update_message_config` | PUT | Update message config |
| `delete_message_config` | DELETE | Delete message config |
| `get_message_events` | GET | List message events |
| `get_message_event` | GET | Get message event details |
| `delete_message_event` | DELETE | Delete message event |

## Quick Start

### Install from PyPI

```bash
pip install mcp-tablecheck
```

### Or clone and install locally

```bash
git clone https://github.com/asgard-ai-platform/mcp-tablecheck.git
cd mcp-tablecheck
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Configure

```bash
cp .env.example .env
# Edit .env with your TableCheck API key
```

| Variable | Description |
|----------|-------------|
| `TABLECHECK_API_KEY` | Your TableCheck API key (required) |
| `TABLECHECK_BASE_URL` | API base URL (default: `https://api.tablecheck.com`) |

### Run

```bash
python mcp_server.py
```

### Claude Code Integration

This project includes `.mcp.json` for auto-discovery. Add to your Claude Code config:

```json
{
  "mcpServers": {
    "tablecheck": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-tablecheck",
      "env": {
        "TABLECHECK_API_KEY": "your_api_key"
      }
    }
  }
}
```

## Usage Examples

Once the MCP server is running and connected to your AI assistant:

### Search Restaurants

**You:** "Find Japanese restaurants near Shibuya with dinner budget under ¥10,000"

**AI:** I found 12 Japanese restaurants near Shibuya within your budget. Here are the top results:

| Restaurant | Cuisine | Dinner Budget | Rating |
|------------|---------|---------------|--------|
| Sushi Yamamoto | Sushi | ¥5,000–¥8,000 | ★★★★☆ |
| Tempura Kondo | Tempura | ¥7,000–¥9,000 | ★★★★★ |

---

### Make a Reservation

**You:** "Book a table for 4 at Sushi Yamamoto for tomorrow at 7pm"

**AI:** I've created reservation #RES-20260411-001 at Sushi Yamamoto:
- Date: April 11, 2026 at 19:00
- Party size: 4
- Status: Confirmed

---

### Check Waitlist

**You:** "Add me to the waitlist at Tempura Kondo for 2 people"

**AI:** You've been added to the waitlist at Tempura Kondo:
- Position: #3
- Party size: 2
- Estimated wait: ~20 minutes

## Architecture

```
mcp-tablecheck/
├── mcp_server.py          # stdio entry point
├── app.py                 # FastMCP singleton
├── config/settings.py     # Endpoints, URL builders, auth headers
├── tools/
│   ├── base_tool.py       # Shared HTTP helpers (GET/POST/PUT/DELETE + retry)
│   ├── directory_tools.py
│   ├── availability_tools.py
│   ├── booking_tools.py
│   ├── web_booking_tools.py
│   ├── crm_tools.py
│   ├── pos_tools.py
│   ├── waitlist_tools.py
│   ├── site_tools.py
│   ├── sync_tools.py
│   └── messaging_tools.py
├── _spec/                 # API specs and tool manifest
├── tests/                 # Tool loading tests
└── scripts/auth/          # Connection test scripts
```

## License

[MIT](LICENSE) — Copyright (c) 2026 Asgard AI Platform (肆佳科技股份有限公司)
