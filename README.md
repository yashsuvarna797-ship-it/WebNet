# WebNet

**A self-hosted webhook testing and inspection platform.**

WebNet is a web application designed to help developers create webhook endpoints, receive incoming HTTP requests, and inspect the data sent by external services.

The goal is to make webhook development and debugging easier by providing a central place to manage endpoints and inspect incoming events.

> **Project status:** Under development

## Tech Stack

- **Backend:** Python, Django
- **Database:** PostgreSQL
- **Database adapter:** Psycopg
- **Environment management:** uv
- **Configuration:** python-dotenv

## Planned Features

- **User authentication** — Account registration, login, and password management.
- **Webhook endpoints** — Create and manage unique URLs for receiving webhook requests.
- **Event inspection** — View incoming requests and their associated data.
- **Request details** — Inspect HTTP methods, headers, query parameters, and request payloads.
- **Dashboard** — Manage endpoints and view received events in one place.

## Project Structure

The application is being developed using separate Django apps to keep responsibilities organised.

| App | Responsibility |
|---|---|
| `accounts` | User authentication and account management |
| `endpoints` | Webhook endpoint creation and management |
| `events` | Receiving and storing incoming webhook requests |
| `dashboard` | Main interface for managing endpoints and inspecting events |

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL

### 1. Clone the repository

```bash
git clone <repository-url>
cd WebNet
```

### 2. Install dependencies

Navigate to the directory containing `pyproject.toml` and run:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the Django project directory.

```env
DJANGO_KEY=your-secret-key
```

Add your PostgreSQL database credentials using the variable names configured in `settings.py`.

### 4. Run database migrations

```bash
uv run python manage.py migrate
```

### 5. Create a superuser

```bash
uv run python manage.py createsuperuser
```

### 6. Start the development server

```bash
uv run python manage.py runserver
```

The application will be available at:

`http://127.0.0.1:8000/`

## Learning Objectives

WebNet is also a practical backend development project focused on understanding:

- HTTP methods and request-response cycles
- REST APIs and webhook architecture
- Django authentication and database relationships
- Handling incoming HTTP requests
- Storing and retrieving event data
- PostgreSQL and database management
- Backend application architecture

## Roadmap

- [x] Django project setup
- [x] PostgreSQL integration
- [x] Initial account authentication workflows
- [x] Webhook endpoint management
- [x] Incoming webhook event processing
- [ ] Event inspection interface
- [ ] Dashboard implementation
- [ ] Testing and deployment

---

**WebNet — Understand what's happening behind every webhook.**
