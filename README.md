# FastAPI Calculator – Secure User Model (Module 10)

This project is a FastAPI-based calculator API extended with a **secure user model**, **Pydantic validation**, **database integration with PostgreSQL**, and a **CI/CD pipeline** using GitHub Actions and Docker Hub.

## Features

- FastAPI app with REST endpoints
- SQLAlchemy `User` model with:
  - `username`, `email`, `password_hash`, `created_at`
  - Unique constraints on `username` and `email`
- Pydantic schemas:
  - `UserCreate` for incoming registration
  - `UserRead` for API responses
- Password hashing and verification using `passlib[bcrypt]`
- Unit and integration tests with `pytest`
- Dockerized application + Postgres
- CI/CD:
  - GitHub Actions runs tests
  - On success, builds and pushes image to Docker Hub

## Running locally

1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/fastapi_calculator.git
   cd fastapi_calculator
