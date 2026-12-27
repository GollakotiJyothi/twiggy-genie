# 🍔 Twiggy Genie

**AI-Powered Food Ordering Assistant using Model Context Protocol (MCP)**

## 1. Project Overview

Twiggy Genie is a food ordering application designed to simplify restaurant discovery and food ordering.

It allows users to search restaurants, explore menus, apply food preferences, manage shopping carts, preview orders, place orders, and track order status.

The application uses **FastAPI** for backend APIs, **MCP (Model Context Protocol)** for exposing food-ordering tools, and HTML, CSS, and JavaScript for the frontend.

## 2. Key Features

- Search restaurants by city.
- Explore restaurant menus and dishes.
- Support Vegetarian, Non-Vegetarian, Jain, and Eggetarian preferences.
- Add dishes to cart.
- View and remove cart items.
- Apply allergen restrictions.
- Validate cart budget.
- Preview orders before confirmation.
- Require additional confirmation for orders above ₹2,000.
- Place orders after preview confirmation.
- Track order status.
- Prevent cancellation of delivered orders.
- Token-based user authentication.
- Display tool activity in the frontend.
- Expose food-ordering operations through eight MCP tools.

## 3. Dataset

The project includes a food-ordering dataset containing:

- 120 restaurants.
- 3,000 dishes.
- Restaurant and dish information across multiple Indian cities.
- Different cuisines and food preferences.
- CSV and JSON dataset files.
- 40 sample user intents.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| MCP | Food-ordering tool integration |
| Pydantic | Data validation |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| JSON and CSV | Dataset storage |
| Pytest | Automated testing |
| Git & GitHub | Version control |
| Render | Application deployment |

## 5. Project Structure

```text
twiggy-genie/
│
├── app/
│   ├── api/
│   │   ├── auth.py
│   │   └── profile.py
│   │
│   ├── mcp/
│   │   └── server.py
│   │
│   ├── models/
│   │   └── profile.py
│   │
│   ├── main.py
│   ├── cart.py
│   └── orders.py
│
├── data/
│   ├── dishes.csv
│   ├── dishes.json
│   ├── intents.json
│   ├── restaurants.csv
│   └── restaurants.json
│
├── frontend/
│   └── index.html
│
├── test_lifecycle.py
├── test_mcp.py
├── test_mcp_order.py
├── test_mcp_security.py
├── test_render_mcp.py
├── eval.py
│
├── ARCHITECTURE.md
├── requirements.txt
├── .python-version
├── .gitignore
└── README.md
```

## 6. Installation and Setup

### Prerequisites

- Python 3.13 or compatible version.
- Git.
- Visual Studio Code or another code editor.

### Step 1: Clone the Repository

```bash
git clone https://github.com/GollakotiJyothi/twiggy-genie.git
```

```bash
cd twiggy-genie
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

For automated testing, install Pytest if it is not already installed:

```bash
pip install pytest
```

### Step 5: Start the FastAPI Application

```bash
uvicorn app.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

Frontend:

http://127.0.0.1:8000/

### Step 6: Access the MCP Server

The MCP server is integrated into the FastAPI application and exposed through a mounted Streamable HTTP endpoint.

Local MCP endpoint:

```text
http://127.0.0.1:8000/mcp/mcp
```

The MCP server runs as part of the FastAPI application. A separate MCP server process is not required for the integrated setup.

### Step 7: Run the Frontend

The FastAPI application serves the frontend automatically at:

http://127.0.0.1:8000/

## 7. MCP Tools

The project provides eight food-ordering tools:

1. `search_restaurants` – Search for restaurants by city and cuisine.
2. `get_menu` – Retrieve restaurant menus.
3. `add_to_cart` – Add dishes to the authenticated user's cart.
4. `view_cart` – View cart items and totals.
5. `preview_order` – Preview an order before confirmation.
6. `place_order` – Place an order using a valid confirmation ID.
7. `track_order` – Track order status.
8. `cancel_order` – Cancel eligible orders.

The MCP server uses Streamable HTTP transport and validates user tokens for authenticated commerce operations.

## 8. Authentication and Security

The application uses token-based authentication.

- Protected API requests require a valid Bearer token.
- User profiles contain food preferences, allergens, city, and budget.
- Dish selection is validated against the user's dietary preference.
- Allergen restrictions are checked before adding dishes.
- Cart totals are validated against the user's budget.
- Orders above ₹2,000 require additional confirmation.
- Delivered orders cannot be cancelled.
- MCP restaurant and dish responses use approved field allowlists.
- MCP transport security enables DNS rebinding protection with configured host and origin allowlists.

## 9. Order Workflow

The application follows this ordering process:

1. Select a food preference.
2. Search for restaurants.
3. Select a restaurant.
4. Explore available dishes.
5. Add dishes to the cart.
6. View the cart.
7. Preview the order.
8. Confirm and place the order.
9. Track the order status.
10. Cancel the order if cancellation is permitted.

### Order Lifecycle

```text
PLACED
   |
   v
ACCEPTED
   |
   v
PREPARING
   |
   v
OUT_FOR_DELIVERY
   |
   v
DELIVERED
```

Delivered orders cannot be cancelled.

## 10. Testing and Evaluation

The following application features were tested:

| Test Case | Result |
|---|---|
| Token creation with Non-Veg preference | Passed |
| User profile authentication | Passed |
| Add Non-Veg dish to cart | Passed |
| View cart | Passed |
| Preview order | Passed |
| Place order | Passed |
| Track order | Passed |
| Cart cleared after order placement | Passed |
| Delivered order cancellation blocked | Passed |
| Allergen restriction | Passed |
| Diet preference restriction | Passed |
| Budget validation | Passed |
| High-value order confirmation | Passed |
| MCP server connection | Passed |
| Availability of all 8 MCP tools | Passed |

### Automated Testing with Pytest

Automated tests were implemented using Pytest.

Run the tests using:

```bash
python -m pytest -v
```

**Latest verified result: 5 tests passed.**

| Automated Test | Result |
|---|---|
| Order lifecycle (`test_lifecycle.py`) | Passed |
| MCP tool availability (`test_mcp.py`) | Passed |
| MCP order workflow (`test_mcp_order.py`) | Passed |
| Restaurant output filtering (`test_mcp_security.py`) | Passed |
| Menu output filtering (`test_mcp_security.py`) | Passed |

The order lifecycle test verifies:

- PLACED
- ACCEPTED
- PREPARING
- OUT_FOR_DELIVERY
- DELIVERED

The MCP tests verify tool availability, order workflow, and approved output fields.

### MCP Evaluation Script

The project includes a reproducible evaluation script:

```bash
python eval.py
```

Latest verified evaluation result:

| Evaluation Metric | Result |
|---|---:|
| Total checks | 6 |
| Passed | 6 |
| Failed | 0 |
| Pass rate | 100% |

The six checks cover:

1. Availability of all eight MCP tools.
2. Restaurant search.
3. Restaurant menu retrieval.
4. Valid vegetarian dish addition.
5. Allergen protection.
6. Authenticated cart retrieval.

The 100% pass rate applies only to these six selected evaluation checks, not to all possible user intents or hidden evaluation tests.

### Remote MCP Testing

The deployed MCP endpoint was tested using an MCP client.

Remote MCP endpoint:

```text
https://twiggy-genie-3tum.onrender.com/mcp/mcp
```

Verified results:

- Remote MCP connection successful.
- All eight MCP tools available.
- Restaurant search successful.
- Remote MCP test passed.

### Live Application Testing

The deployed application was tested with the following workflow:

- Selected Non-Vegetarian food preference.
- Added Hyderabadi Chicken Biryani (Large) to the cart.
- Successfully placed an order worth ₹286.
- Tracked the order through its delivery lifecycle.
- Verified that cancellation was rejected after delivery.

## 11. Live Deployment

**Live Application:**

https://twiggy-genie-3tum.onrender.com/

**GitHub Repository:**

https://github.com/GollakotiJyothi/twiggy-genie

**Health Endpoint:**

https://twiggy-genie-3tum.onrender.com/health

**Remote MCP Endpoint:**

https://twiggy-genie-3tum.onrender.com/mcp/mcp

## 12. Current Limitations and Future Enhancements

- Integrate a full LLM-based conversational agent.
- Improve multi-turn natural-language food ordering.
- Add conversational clarification and confirmation flows.
- Strengthen prompt-injection protection for untrusted menu data.
- Expand evaluation coverage across all 40 sample intents.
- Add persistent database storage for users, carts, and orders.
- Integrate real-time order tracking.
- Improve restaurant distance and delivery-time calculations.

**Implementation note:** User profiles, tokens, carts, and orders currently use in-memory storage. Order status progression is simulated. A full LLM-based conversational agent is not yet integrated.

## 13. Project Goal

Twiggy Genie demonstrates how modern backend APIs and Model Context Protocol can be used to organize food discovery and ordering workflows.

The project focuses on authentication, food preference validation, cart management, order confirmation, MCP tool integration, security checks, and order tracking.