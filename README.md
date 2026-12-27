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

## 3. Dataset

The project includes a food-ordering dataset containing:

- 120 restaurants.
- 3,000 dishes.
- Restaurant and dish information across multiple Indian cities.
- Different cuisines and food preferences.
- CSV and JSON dataset files.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API development |
| MCP | Food-ordering tool integration |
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

### Step 5: Start the FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API Documentation:

http://127.0.0.1:8000/docs

### Step 6: Start the MCP Server

Open another terminal, activate the virtual environment, and run:

```bash
python -m app.mcp.server
```

MCP Server URL:

http://127.0.0.1:8001/mcp

### Step 7: Open the Frontend

The FastAPI application serves the frontend at:

http://127.0.0.1:8000/

Alternatively, open another terminal and run:

```bash
python -m http.server 5500 --directory frontend
```

Then open:

http://127.0.0.1:5500

## 7. MCP Tools

The project provides eight food-ordering tools:

1. `search_restaurants` – Search for restaurants.
2. `get_menu` – Retrieve restaurant menus.
3. `add_to_cart` – Add dishes to the cart.
4. `view_cart` – View cart items and totals.
5. `preview_order` – Preview an order before confirmation.
6. `place_order` – Place a confirmed order.
7. `track_order` – Track order status.
8. `cancel_order` – Cancel eligible orders.

## 8. Authentication and Security

The application uses token-based authentication.

- Protected API requests require a valid Bearer token.
- User profiles contain food preferences, allergens, city, and budget.
- Dish selection is validated against the user's diet preference.
- Allergen restrictions are checked before adding dishes.
- Cart totals are validated against the user's budget.
- Orders above ₹2,000 require additional confirmation.
- Delivered orders cannot be cancelled.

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

## 10. Testing

The following application features were tested successfully:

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

**Latest verified test result: 2 Passed**

| Automated Test | Result |
|---|---|
| Order lifecycle test (`test_lifecycle.py`) | Passed |
| MCP tools test (`test_mcp.py`) | Passed |

The order lifecycle test verifies:

- PLACED
- ACCEPTED
- PREPARING
- OUT_FOR_DELIVERY
- DELIVERED

The MCP test verifies the connection to the MCP server and availability of all eight tools.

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

## 12. Future Enhancements

- Improve natural-language food ordering.
- Add real-time order tracking.
- Integrate restaurant distance and delivery-time calculations.
- Improve multi-turn conversational ordering.
- Add persistent user and order storage.
- Expand automated end-to-end evaluation.

## 13. Project Goal

Twiggy Genie demonstrates how modern backend APIs and Model Context Protocol can be used to organize food discovery and ordering workflows.

The project focuses on authentication, food preference validation, cart management, order confirmation, MCP tool integration, and order tracking.