# E-commerce API

A small backend for an e-commerce platform using Django and Django REST Framework.

## Setup

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run migrations:

```powershell
python manage.py migrate
```

4. Seed sample products:

```powershell
python manage.py seed_data
```

5. Run the development server:

```powershell
python manage.py runserver
```

## API Endpoints

- `GET /api/products/` — list products, support filters `category`, `min_price`, `max_price`, `search`
- `GET /api/products/<id>/` — product details
- `POST /api/products/` — add a new product
- `POST /api/orders/` — place a new order

## Order Example

```powershell
curl -X POST http://127.0.0.1:8000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "Jane Doe",
    "customer_email": "jane@example.com",
    "items": [
      {"product_id": 1, "quantity": 2},
      {"product_id": 3, "quantity": 1}
    ]
  }'
```
