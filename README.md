# Day 56: REST API with Authentication

A Flask REST API for managing notes with API key authentication using custom decorators.

## Features

- **Custom Authentication Decorator** (`@require_auth`)
- **Public Endpoint** - Welcome message (no auth required)
- **Protected Endpoints** - CRUD operations (auth required)
- **In-Memory Storage** - No database needed
- **Comprehensive Tests** - 8 pytest tests

## API Endpoints

### Public
- `GET /` - Welcome message

### Protected (Requires X-API-Key header)
- `GET /notes` - Get all notes
- `POST /notes` - Create new note
- `GET /notes/<id>` - Get note by ID
- `DELETE /notes/<id>` - Delete note by ID

## Authentication

All protected endpoints require an `X-API-Key` header.

**Valid API Keys:**
- `abc123`
- `xyz789`

## Installation
```bash
pip install flask pytest
```

## Running the App
```bash
python app.py
```

## Testing
```bash
pytest test_app.py -v
```

## Example Usage

**With valid API key:**
```python
import requests

headers = {'X-API-Key': 'abc123'}
response = requests.get('http://localhost:5000/notes', headers=headers)
print(response.json())
```

**Without API key (returns 401):**
```python
response = requests.get('http://localhost:5000/notes')
# Returns: {"error": "Missing API key"}
```

## What I Learned

- How to read request headers in Flask
- Building authentication decorators
- API key validation patterns
- Testing protected endpoints with pytest
- HTTP 401 (Unauthorized) status codes

## Project Stats

- **Lines of Code:** ~80
- **Tests:** 8/8 passing
- **Time Spent:** 4 hours
- **Built from Memory:** ~75%

## Part of 10-Day Consolidation Plan

Day 56/60 - Focus: Flask + Advanced Decorators + Authentication