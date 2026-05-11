# Cloud E-commerce REST API

MAX 5 Final Project

## Project Description

This project is a cloud-ready e-commerce REST API built with FastAPI.

The application supports:

- User registration and login
- JWT authentication
- Product management
- Order management
- Request logging
- Threat monitoring
- Neural network threat detection using Brain.js

The system logs suspicious activities such as:
- repeated failed logins
- requests to unknown endpoints
- abnormal request patterns

A neural network model analyzes collected logs and returns a threat verdict.

---

# Technologies Used

## Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Passlib

## AI Detection
- Node.js
- Brain.js

---

# Project Structure

```bash
backend/
ai-detector/
screenshots/ 
```

# Setup Instructions

## Backend

```bash
cd backend

python -m venv venv

source venv/bin/activate
# Windows:
# venv\Scripts\activate

pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose python-dotenv

uvicorn app.main:app --reload
```

API Docs:
http://127.0.0.1:8000/docs

---

## AI Detector

```bash
cd ai-detector

npm install

node train.js

node detect.js
```