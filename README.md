# SampleFastAPI

A sample FastAPI project demonstrating a layered architecture with controllers, services, repositories, and models. The project supports session and message management with role-based message filtering.

## Features
- Session creation and management
- Message creation and retrieval for sessions
- Role-based message filtering (user/assistant)
- Dependency injection for services
- Pydantic models for data validation
- Enum support for roles
- Modular structure for scalability
- Unit and integration tests with pytest

## Project Structure
```
chat-session-assignment/
├── controller/           # API route handlers (controllers)
│   ├── message_controller.py
│   └── session_controller.py
├── model/                # Pydantic models and enums
│   ├── message_model.py
│   └── session_model.py
├── repository/           # Data access layer
│   ├── message_repository.py
│   └── session_repository.py
├── service/              # Business logic layer
│   ├── message_service.py
│   └── session_service.py
├── tests/                # Unit and integration tests
│   ├── test_controller/
│   ├── test_repository/
│   └── test_service/
├── dependencies.py       # Dependency injection functions
├── db.py                 # Database setup (if any)
├── main.py               # FastAPI app entrypoint
├── router.py             # Main router including all controllers
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

## Getting Started

### Prerequisites
- Python 3.8+
- pip

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

### API Endpoints
- `POST /sessions/` - Create a new session
- `POST /sessions/{session_id}/messages` - Add a message to a session
- `GET /sessions/{session_id}/messages` - Get messages for a session (optional `role` query param)

### Testing
Run all tests with:
```bash
pytest
```

## Notes
- Roles are defined as an Enum (`user`, `assistant`).
- Role filtering in message retrieval is done via a query parameter.
- All dependencies are injected using FastAPI's `Depends`.
