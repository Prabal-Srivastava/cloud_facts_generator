# AWS Service Comparator - Backend

Flask API backend for AWS service comparison application.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

- `GET /api/health` - Health check
- `GET /api/categories` - Get all service categories
- `GET /api/services` - Get all services (optional query param: `category`)
- `GET /api/services/<service_id>` - Get specific service details
- `POST /api/compare` - Compare services (body: `{"service_ids": [...]}`)
- `POST /api/project-ideas` - Get project ideas (body: `{"service_ids": [...]}`)
