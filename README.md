# FastAPI Geo Address Book API

A minimal and well-structured REST API application for managing an Address Book with geospatial features, built with **Python 3**, **FastAPI**, and **SQLite**.

## 🚀 Features
- **CRUD Operations**: Create, Read, Update, and Delete addresses.
- **Geospatial Queries**: Search for addresses within a specific distance (in kilometers) from given latitude and longitude coordinates.
- **Clean Architecture**: Separation of concerns into routers, services, repositories, and models.
- **Data Validation**: Secure input parsing and validation powered by Pydantic.
- **Database**: SQLite integrated with SQLAlchemy.

---

## 🛠 Prerequisites
- **Python 3.13+** recommended
- **UV**: An ultra-fast Python package and project manager.
  - Install via: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Or via pip: `pip install uv`

---

## 📦 Setup and Installation

1. **Clone the repository** (if applicable) and navigate to the project directory:
   ```bash
   git clone <repo_url>
   cd fastapi-geo-address-book-api
   ```

2. **Install dependencies and setup the virtual environment using UV**:
   UV automatically creates a virtual environment (`.venv`) and installs the dependencies defined in `pyproject.toml`.
   ```bash
   uv sync
   ```

---

## 🏃 Running the Application

Start the FastAPI application using UV:

```bash
uv run fastapi dev src/main.py
```

The application will start on `http://127.0.0.1:8000`.

---

## 📖 API Documentation & Swagger UI
FastAPI automatically generates interactive API documentation. You can access it in your browser at:
**[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## 🔥 Example API Requests

### 1. Create a New Address (`POST /addresses/`)
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/addresses/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Eiffel Tower",
  "latitude": 48.8584,
  "longitude": 2.2945
}'
```

### 2. Retrieve an Address by ID (`GET /addresses/{id}`)
```bash
curl -X 'GET' \
  'http://127.0.0.1:8000/addresses/1' \
  -H 'accept: application/json'
```

### 3. Search Nearby Addresses (`GET /addresses/search/nearby`)
Searches for addresses within `10` kilometers of coordinates `48.85` (lat), `2.29` (lon):
```bash
curl -X 'GET' \
  'http://127.0.0.1:8000/addresses/search/nearby?lat=48.85&lon=2.29&distance_km=10' \
  -H 'accept: application/json'
```

### 4. Update an Address (`PUT /addresses/{id}`)
```bash
curl -X 'PUT' \
  'http://127.0.0.1:8000/addresses/1' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Eiffel Tower (Paris)"
}'
```

### 5. Delete an Address (`DELETE /addresses/{id}`)
```bash
curl -X 'DELETE' \
  'http://127.0.0.1:8000/addresses/1' \
  -H 'accept: */*'
```

---

## 🏗 Architecture & Project Structure
```text
src/
├── api/             # API Router endpoints
├── core/            # Config, logger, standard exceptions
├── db/              # SQLAlchemy Database Setup & Session mapping
├── models/          # SQLAlchemy ORM Models
├── repositories/    # Database queries and persistence layer
├── schemas/         # Pydantic validation Models (Request/Response)
├── services/        # Business Logic & complex calculations (e.g., Haversine formula)
└── main.py          # FastAPI application initialization
```
