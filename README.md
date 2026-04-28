# Blog REST API

A RESTful backend API for a blogging platform built with **Python**, **FastAPI**, and **MySQL**.

## Tech Stack
- Python 3.10+
- FastAPI
- MySQL + SQLAlchemy ORM
- JWT Authentication
- Pydantic for validation

## Features
- User registration and login with JWT auth
- Create, read, update, delete blog posts
- Category management
- Only author can edit/delete their own post
- Filter posts by category
- Pagination on post listing
- Global error handling

## Project Structure
```
blog-api/
├── app/
│   ├── main.py          # App entry point
│   ├── database.py      # DB connection
│   ├── auth.py          # JWT logic
│   ├── models/
│   │   ├── models.py    # Database tables
│   │   └── schemas.py   # Request/Response structure
│   └── routers/
│       ├── auth.py      # Register & Login APIs
│       ├── posts.py     # Post APIs
│       └── categories.py # Category APIs
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Create MySQL Database
```sql
CREATE DATABASE blogdb;
```

### 2. Update DB credentials
Open `app/database.py` and update:
```python
DATABASE_URL = "mysql+pymysql://your_username:your_password@localhost/blogdb"
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
uvicorn app.main:app --reload
```

### 5. Test APIs
Open Postman and test at: `http://localhost:8000`

## API Endpoints

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | /register | No | Register new user |
| POST | /login | No | Login and get JWT token |
| POST | /posts | Yes | Create a post |
| GET | /posts | No | Get all posts (with pagination) |
| GET | /posts/{id} | No | Get single post |
| PUT | /posts/{id} | Yes | Update your post |
| DELETE | /posts/{id} | Yes | Delete your post |
| POST | /categories | Yes | Create category |
| GET | /categories | No | Get all categories |

## How to use JWT in Postman
After login, copy the `access_token` from response.
In Postman → Headers → Add:
```
Key: Authorization
Value: Bearer your_token_here
```
