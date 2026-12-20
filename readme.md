# LinkPulse — URL Shortening Platform

LinkPulse is a full-stack web application that allows users to create shortened URLs, manage their links, and monitor link activity through analytics.

The application provides guest link creation and authenticated user accounts, with a React frontend, FastAPI backend, and PostgreSQL database.

## 1. Project Overview

LinkPulse provides two main experiences:

**Guest users**
- Create shortened URLs without creating an account.
- Access and manage their guest links.
- View link activity and click statistics.

**Authenticated users**
- Register and log in securely.
- Create and manage shortened URLs.
- Use custom short codes where available.
- View link analytics.
- Manage link expiration and activation status.

## 2. Technologies Used

| Component | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Authentication | JWT |
| Password security | Passlib, bcrypt |
| API documentation | Swagger UI |
| Containerization | Docker, Docker Compose |
| Testing | Pytest, HTTPX |

## 3. Application Architecture

The application follows a client-server architecture.

1. The React frontend provides the user interface.
2. The FastAPI backend processes authentication, URL management, and redirects.
3. PostgreSQL stores application data.
4. SQLAlchemy handles database operations.
5. Alembic manages database schema migrations.
6. Docker Compose runs the application services.

## 4. Main Features

### Authentication
- User registration.
- User login.
- JWT-based authentication.
- Protected user operations.

### URL Management
- Automatic short-code generation.
- Custom short codes for authenticated users.
- Guest URL creation.
- URL activation and deactivation.
- URL expiration management.
- Link deletion.

### Analytics
- Total click tracking.
- Last-click information.
- Redirect tracking.
- Analytics displayed through the frontend.

### Security
- Password hashing.
- JWT authentication.
- Protected API endpoints.
- User-specific URL management.
- CORS configuration.

## 5. Project Structure

```text
linkpulse/
├── alembic/
│   └── versions/
├── app/
│   ├── routers/
│   ├── services/
│   ├── utils/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── frontend/
│   ├── public/
│   └── src/
│       ├── api/
│       ├── auth/
│       ├── components/
│       ├── lib/
│       └── pages/
├── scripts/
├── tests/
├── docker-compose.yml
├── Dockerfile.backend
├── requirements.txt
├── alembic.ini
└── readme.md
```

## 6. Running the Application with Docker

### Requirements

- Docker
- Docker Compose

### Start the application

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd linkpulse
```

Build and start the services:

```bash
docker compose up --build -d
```

Check the running containers:

```bash
docker compose ps
```

### Application URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| API documentation | http://localhost:8000/docs |
| Health check | http://localhost:8000/health |

To stop the application:

```bash
docker compose down
```

To stop and remove the containers while preserving database data, use the command above. Do not use `docker compose down -v` unless you intend to delete the database volume.

## 7. API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/auth/register` | Register a user |
| POST | `/api/v1/auth/login` | Authenticate a user |
| GET | `/api/v1/auth/me` | Retrieve current user |

### URL Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/urls/` | Create a shortened URL |
| GET | `/api/v1/urls/my-urls` | Retrieve user's URLs |
| GET | `/api/v1/urls/{short_code}/analytics` | Retrieve URL analytics |
| PATCH | `/api/v1/urls/{short_code}/activate` | Activate a URL |
| PATCH | `/api/v1/urls/{short_code}/deactivate` | Deactivate a URL |
| PATCH | `/api/v1/urls/{short_code}/expiration` | Update expiration |
| DELETE | `/api/v1/urls/{short_code}` | Delete a URL |

### Redirection

| Method | Endpoint | Description |
|---|---|---|
| GET | `/{short_code}` | Redirect to the original URL |

## 8. Testing

The backend tests can be executed using:

```bash
python -m pytest -v
```

To run a specific test file:

```bash
python -m pytest -v tests/test_urls.py
```

The frontend production build can be checked using:

```bash
cd frontend
npm run build
```

The application should also be manually tested for:

- User registration and login.
- URL shortening.
- URL redirection.
- Analytics and click tracking.
- User-specific link access.
- URL expiration and activation.

## 9. Development and Project Contributions

This section documents the work performed during the project.

The individual contributions should describe the actual work completed, including:

- Frontend configuration and integration.
- Backend configuration and integration.
- Database and Docker setup.
- Application testing and debugging.
- Documentation and project presentation.

**Project origin:** Add the original repository link and acknowledge its original authors if this project is based on an existing GitHub repository. Clearly distinguish the original implementation from the modifications and integration performed during this project.

## 10. Future Improvements

Potential improvements include:

- Deploying the application to a public hosting platform.
- Automated CI/CD workflows.
- QR code generation.
- More detailed analytics.
- Additional automated integration tests.
- Production security configuration.

---

**Project:** LinkPulse  
**Type:** Full-stack web application  
**Purpose:** URL shortening and link management
