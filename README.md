# 📚 Book Store API

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-Backend-success?style=for-the-badge)
![JWT](https://img.shields.io/badge/JWT-Secured-blue?style=for-the-badge)
![SQLModel](https://img.shields.io/badge/SQLModel-ORM-orange?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-yellow?style=for-the-badge)
![Tests](https://img.shields.io/badge/Testing-Pytest-red?style=for-the-badge)

### A Production-Oriented REST API built with FastAPI, SQLModel and JWT Authentication

Securely manage books, users, and orders using a modern API architecture designed around clean code, authentication, database abstraction, and automated testing.

</div>

---

# 📖 Overview

The **Book Store API** is a RESTful backend application developed using **FastAPI** and **SQLModel**.

The project demonstrates how modern backend systems can be built using:

- Clean API design
- JWT-based authentication
- Database abstraction through ORM
- Secure user management
- Order ownership validation
- File upload handling
- Middleware implementation
- Background task processing
- Automated testing

The application simulates a real-world online bookstore where authenticated users can browse books, place orders, and manage their own resources securely.

---

# 🎯 Project Objectives

This project was developed to demonstrate practical implementation of:

✅ REST API Development

✅ FastAPI Framework

✅ JWT Authentication

✅ Role-Based Access Concepts

✅ SQLModel ORM

✅ Database Management

✅ Dependency Injection

✅ Middleware Usage

✅ Background Tasks

✅ File Upload Handling

✅ Automated Testing

✅ Secure Route Protection

---

# ✨ Core Features

## 👤 User Authentication System

The API provides a complete authentication workflow.

### Registration

Users can:

- Create an account
- Store credentials securely
- Access protected resources after login

### Login

Users can authenticate using:

- Username
- Password

Upon successful authentication:

- JWT Access Token is generated
- User identity is embedded inside token payload
- Token can be used to access protected routes

### Protected Routes

Sensitive endpoints require:

```http
Authorization: Bearer <JWT_TOKEN>
```

Unauthorized requests are automatically rejected.

---

## 📚 Book Management

The API allows complete management of books.

### Create Books

Store information such as:

- Book Name
- Author Name
- Price

### Retrieve Books

Users can:

- View all books
- View a specific book

### Update Books

Supports:

- Full Update (PUT)
- Partial Update (PATCH)

### File Upload Support

Users can upload files associated with books.

Examples:

- PDF
- Images
- Documents

Uploaded files are stored and served through static file handling.

---

## 🛒 Order Management

The order module simulates a real bookstore purchasing workflow.

### Create Orders

Authenticated users can:

- Select books
- Create orders

### View Orders

Each user can only view:

- Their own orders

### Update Orders

Users can modify:

- Existing orders
- Authorized resources only

### Ownership Validation

Security checks ensure:

- User A cannot access User B's orders
- Unauthorized modifications are prevented

This mirrors how production-grade e-commerce systems operate.

---

# 🏗 System Architecture

```text
Client
   │
   ▼
FastAPI Routes
   │
   ▼
Authentication Layer
   │
   ▼
Business Logic
   │
   ▼
SQLModel ORM
   │
   ▼
SQLite Database
```

The architecture separates:

- API Layer
- Authentication Layer
- Database Layer
- Business Logic Layer

making the project maintainable and scalable.

---

# ⚙ Technology Stack

## Backend Framework

### FastAPI

FastAPI was selected because it provides:

- High performance
- Automatic OpenAPI documentation
- Dependency injection
- Type validation
- Async support

---

## Database ORM

### SQLModel

SQLModel combines:

- SQLAlchemy
- Pydantic

allowing:

- Type-safe models
- Cleaner code
- Reduced boilerplate

---

## Authentication

### JWT (JSON Web Tokens)

JWT provides:

- Stateless authentication
- Secure user verification
- Token-based authorization

Benefits:

- Scalable
- Lightweight
- Widely adopted

---

## Database

### SQLite

Used for:

- Rapid development
- Lightweight deployment
- Easy testing

---

## Testing

### Pytest

Automated tests validate:

- Authentication
- Book operations
- Order operations

---

# 📂 Project Structure

```text
Book_Store_API
│
├── app
│   │
│   ├── auth
│   │   ├── dependencies.py
│   │   ├── jwt_handler.py
│   │   ├── model.py
│   │   ├── passward.py
│   │   ├── router.py
│   │   └── schemas.py
│   │
│   ├── routers
│   │   ├── books.py
│   │   └── orders.py
│   │
│   ├── database.py
│   ├── logger.py
│   ├── main.py
│   ├── models.py
│   └── setting.py
│
├── tests
│   ├── test_auth.py
│   ├── test_book.py
│   └── test_order.py
│
├── uploaded_files
│
├── bookstore.db
├── bookStore.log
├── book_summary.txt
├── order_summary.txt
│
├── requirements.txt
└── pytest.ini
```

---

# 🔐 Authentication Flow

```text
Register User
      │
      ▼
Store User
      │
      ▼
Login
      │
      ▼
Generate JWT Token
      │
      ▼
Protected Endpoints
      │
      ▼
Authorize Request
```

---

# 🚀 Installation Guide

## Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/book-store-api.git
```

```bash
cd book-store-api
```

---

## Step 2: Create Virtual Environment

### Windows

```bash
python -m venv venv
```

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4: Configure Environment Variables

Create:

```env
.env
```

Add:

```env
BASE_URL=sqlite:///bookstore.db

APP_NAME=Book Store API

APP_VERSION=1.0.0
```

---

## Step 5: Start Application

```bash
uvicorn app.main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

---

# 📘 API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

# 📌 Available Endpoints

## Authentication

| Method | Endpoint | Description |
|----------|----------|----------|
| POST | /auth/register | Register User |
| POST | /auth/login | Login User |

---

## Books

| Method | Endpoint | Description |
|----------|----------|----------|
| GET | /books | Get All Books |
| GET | /books/{id} | Get Single Book |
| POST | /books | Create Book |
| PUT | /books/{id} | Replace Book |
| PATCH | /books/{id} | Update Book |
| POST | /books/upload-file | Upload File |

---

## Orders

| Method | Endpoint | Description |
|----------|----------|----------|
| GET | /orders | Get User Orders |
| GET | /orders/{id} | Get Order |
| POST | /orders | Create Order |
| PUT | /orders/{id} | Replace Order |
| PATCH | /orders/{id} | Update Order |

---

# 🧪 Testing

The project includes automated tests.

Run all tests:

```bash
pytest
```

Run individual test suites:

```bash
pytest tests/test_auth.py
```

```bash
pytest tests/test_book.py
```

```bash
pytest tests/test_order.py
```

---

# 📊 Logging System

The application generates logs for:

- API activity
- Book operations
- Order operations
- Background tasks

Generated files:

```text
bookStore.log
book_summary.txt
order_summary.txt
```

These logs help monitor application behavior and debug issues.

---

# 🔒 Security Considerations

Implemented security measures include:

### Password Protection

Passwords are:

- Never stored in plain text
- Hashed before storage

### JWT Security

Tokens:

- Verify user identity
- Protect private resources
- Enable stateless authentication

### Resource Ownership

Order endpoints verify:

- Resource owner
- User authorization

preventing unauthorized access.

---

# 🚀 Future Enhancements

Potential improvements include:

- PostgreSQL Support
- Docker Deployment
- Refresh Tokens
- Role-Based Access Control (RBAC)
- Email Verification
- Password Reset
- Pagination
- Search & Filtering
- Redis Caching
- CI/CD Pipelines
- Kubernetes Deployment
- Cloud Deployment (AWS/Azure/GCP)

---

# 💡 Learning Outcomes

This project demonstrates proficiency in:

- FastAPI Development
- REST API Design
- Authentication & Authorization
- SQLModel ORM
- Dependency Injection
- Middleware
- Background Tasks
- Testing
- File Management
- Secure Backend Development

---

# 👨‍💻 Author

### Rehan Nazir

Backend Developer | FastAPI Developer | Python Developer

Built as a practical implementation of modern backend development principles using FastAPI, SQLModel, JWT Authentication, and RESTful API architecture.

---

# ⭐ If you found this project useful

Consider giving the repository a star and sharing feedback.
