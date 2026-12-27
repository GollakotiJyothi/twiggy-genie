
# Twiggy Genie - System Architecture

## 1. Overview

Twiggy Genie is an AI-powered food ordering application that uses FastAPI and Model Context Protocol (MCP) to provide restaurant discovery and food ordering capabilities.

## 2. High-Level Architecture

The application consists of three main layers:

1. Frontend - User interface for restaurant search, menu browsing, cart management and order tracking.
2. Backend - FastAPI application responsible for authentication, profiles, cart operations and order management.
3. MCP Server - Exposes food commerce operations as MCP tools for external AI clients.

## 3. Technology Stack

- Python
- FastAPI
- Model Context Protocol (MCP)
- Pydantic
- HTML, CSS and JavaScript
- JSON and CSV datasets
- Pytest
- Render
- Git and GitHub

## 4. Main Components

### Frontend

Location: `frontend/index.html`

Responsibilities:
- Display restaurants and menus.
- Allow users to select dietary preferences.
- Add and remove dishes from cart.
- Preview and place orders.
- Track and cancel orders.

### Authentication

Location: `app/api/auth.py`

Responsibilities:
- Create user authentication tokens.
- Store user profiles.
- Validate Bearer tokens.
- Protect authenticated operations.

### Cart and Commerce

Location: `app/cart.py`

Responsibilities:
- Validate dish availability.
- Enforce dietary preferences.
- Check allergens.
- Enforce user budget.
- Manage user-specific carts.

### Order Management

Location: `app/orders.py`

Responsibilities:
- Preview orders.
- Generate confirmation IDs.
- Require additional confirmation for high-value orders.
- Place orders.
- Track order status.
- Prevent cancellation of delivered orders.

### MCP Server

Location: `app/mcp/server.py`

Exposes eight MCP tools:

1. `search_restaurants`
2. `get_menu`
3. `add_to_cart`
4. `view_cart`
5. `preview_order`
6. `place_order`
7. `track_order`
8. `cancel_order`

The MCP server uses typed tool parameters and validates user tokens for user-specific commerce operations.

## 5. Request Flow

1. User interacts with the frontend or an MCP client.
2. Authentication creates or validates a user token.
3. The backend retrieves the user's profile.
4. Restaurant and menu information is retrieved from the datasets.
5. Cart operations validate diet, allergens and budget.
6. Order preview generates a confirmation ID.
7. Order placement validates confirmation and creates an order.
8. Order tracking returns the current order status.

## 6. Security and Guardrails

- Bearer token authentication for protected API operations.
- User-specific cart and order access.
- Dietary preference validation.
- Allergen checks.
- Budget enforcement.
- High-value order confirmation.
- Delivered orders cannot be cancelled.
- MCP restaurant and dish outputs use approved field allowlists.
- MCP transport security enables DNS rebinding protection and configured host/origin allowlists.

## 7. Testing

The project includes automated tests for:

- Order lifecycle.
- MCP tool availability.
- MCP order workflow.
- Restaurant and menu output filtering.

Tests are executed using:

```bash
python -m pytest -v
```

The remote MCP endpoint is also tested using an MCP client.

## 8. Deployment

The FastAPI application is deployed on Render.

The application serves the frontend and exposes the MCP Streamable HTTP endpoint.

MCP endpoint:

`https://twiggy-genie-3tum.onrender.com/mcp/mcp`

Health endpoint:

`https://twiggy-genie-3tum.onrender.com/health`

## 9. Current Limitations

- User profiles, tokens, carts and orders use in-memory storage.
- A persistent production database is not yet integrated.
- Order status progression is simulated.
- A full LLM-based conversational agent is not yet integrated.
