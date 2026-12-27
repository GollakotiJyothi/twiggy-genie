# Twiggy Genie 🍔

**AI-Powered Food Ordering Assistant using MCP**

## 1. Project Overview

Twiggy Genie is an AI-powered food ordering application that helps users discover restaurants, explore menus, manage carts, preview orders, place orders, and track or cancel orders.

The project uses FastAPI for backend APIs and Model Context Protocol (MCP) to expose food-ordering tools.

## 2. Key Features

- Search restaurants by city and cuisine.
- Explore restaurant menus.
- Add dishes to cart.
- View and remove cart items.
- Apply diet and allergen restrictions.
- Validate cart budget.
- Preview orders before confirmation.
- Place orders with confirmation.
- Track order status.
- Cancel orders.
- Separate user authentication using tokens.

## 3. Technologies Used

- Python
- FastAPI
- MCP (Model Context Protocol)
- HTML
- CSS
- JavaScript
- JSON

## 4. Project Structure

```text
├── app/
│   ├── api/
│   │   ├── auth.py
│   │   └── profile.py
│   ├── mcp/
│   │   └── server.py
│   ├── models/
│   │   └── profile.py
│   ├── main.py
│   ├── cart.py
│   └── orders.py
│
├── data/
├── frontend/
│   └── index.html
├── test_mcp.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Installation and Setup

### Step 1: Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Step 2: Start FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend URL:

`http://127.0.0.1:8000`

API Documentation:

`http://127.0.0.1:8000/docs`

### Step 3: Start MCP Server

Open another terminal:

```bash
python -m app.mcp.server
```

MCP Server URL:

`http://127.0.0.1:8001/mcp`

### Step 4: Start Frontend

Open another terminal:

```bash
python -m http.server 5500 --directory frontend
```

Open in browser:

`http://127.0.0.1:5500`

## 6. MCP Tools

The MCP server exposes the following eight tools:

1. `search_restaurants`
2. `get_menu`
3. `add_to_cart`
4. `view_cart`
5. `preview_order`
6. `place_order`
7. `track_order`
8. `cancel_order`

## 7. Authentication

The application uses token-based authentication. Protected API requests require a valid Bearer token.

## 8. Order Workflow

1. Search for restaurants.
2. Explore the menu.
3. Add dishes to cart.
4. Preview the order.
5. Confirm and place the order.
6. Track or cancel the order.

## 9. Testing

Run the MCP connection test:

```bash
python test_mcp.py
```

The test verifies that the MCP server is accessible and lists its available tools.

## 10. Project Goal

The goal of Twiggy Genie is to demonstrate how food ordering workflows can be organized using FastAPI, authentication, and MCP tools.