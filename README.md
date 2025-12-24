# 🚀 Retail Analytics Backend (FastAPI)

The **Retail Analytics Backend** is a high-performance, asynchronous Python service that serves as the backbone of our platform. It manages complex e-commerce logic, performs data persistence, and provides a secure proxy layer for AI agent interactions.

---

## ✨ Key Features

### 🛒 Commerce Operations
- **Product Management**: Robust search and filtering of the product catalog.
- **Order Lifecycle**: Handles the full flow from order creation to status tracking.
- **Identity & Profiles**: User registration, authentication, and comprehensive profile views.
- **Persistent Cart Engine**: Database-driven basket management that synchronizes across every user device.

### 🛡️ Secure AI Proxy (Agent Middleware)
- **Tool Isolation**: Provides restricted commerce endpoints (Tools) that the AI agent can use.
- **Scope Enforcement**: Every agent request is strictly filtered by the authenticated `user_id`, ensuring no data leakages between users.
- **Intelligent Routing**: Proxies chat requests to the n8n orchestrator while handling error states and timeouts gracefully.

### 📈 Analytics & Logic
- **Real-time Stats**: Endpoints calculating aggregated sales, user counts, and inventory levels.
- **Schema Validation**: 100% Pydantic-powered request/response validation.

---

## 🛠️ Tech Stack
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Asynchronous Python)
- **ORM**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/)
- **Validation**: [Pydantic v2](https://docs.pydantic.dev/)
- **Networking**: [HTTPX](https://www.python-httpx.org/) (Async HTTP Client)
- **Database**: PostgreSQL

---

## 📦 Installation & Setup

### 1. Requirements
Ensure you have [uv](https://github.com/astral-sh/uv) installed for the fastest package management.

### 2. Configure Environment
```bash
cp .env.example .env
# Set your DATABASE_URL and N8N_WEBHOOK_URL
```

### 3. Sync & Run
```bash
uv sync
uv run uvicorn main:app --reload --port 8000
```

---

## 📡 API Reference

| Category | Endpoint | Method | Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `/agent/chat` | `POST` | Secure proxy to n8n AI orchestrator. |
| **Cart** | `/cart/` | `POST` | Sync/Add items to the persistent cart. |
| **Products** | `/products/` | `GET` | Search and filter the product catalog. |
| **Favorites** | `/favorites/` | `POST` | Add products to the user's wishlist. |
| **Analytics**| `/analytics/stats` | `GET`| Fetch platform-wide metrics. |
