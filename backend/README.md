# SaaS Application (FastAPI + React)

A full-stack subscription-based SaaS application with authentication, role-based access, project management, and Stripe billing integration.

---

# Features

## Authentication

* User registration
* User login using JWT
* Password hashing using bcrypt

## Roles

* User
* Admin

## Project Management

* Create projects
* Free plan limit (restricted number of projects)
* Pro plan with extended access

## Subscription System

* Stripe checkout integration
* Webhook handling
* Automatic subscription updates

---

# Tech Stack

## Backend

* FastAPI
* SQLAlchemy
* MySQL
* Stripe API
* JWT (python-jose)

## Frontend

* React (Vite)
* Fetch API

---

# Backend Setup

## 1. Navigate to backend

```bash
cd backend
```

## 2. Create virtual environment

```bash
python -m venv .venv
```

## 3. Activate environment (Windows)

```bash
.\.venv\Scripts\activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 5. Run server

```bash
python -m uvicorn main:app --reload
```

---

# Backend URLs

* Base URL: http://127.0.0.1:8000
* API Docs: http://127.0.0.1:8000/docs

---

# Database Setup (MySQL)

## 1. Create database

```sql
CREATE DATABASE saas_db;
```

## 2. Configure environment variables (.env)

```env
DATABASE_URL=mysql+pymysql://root:password@localhost/saas_db
```

---

# Frontend Setup

## 1. Navigate to frontend

```bash
cd frontend
```

## 2. Install dependencies

```bash
npm install
```

## 3. Run frontend

```bash
npm run dev
```

---

# Frontend URL

http://localhost:5173

---

# Authentication Flow

1. Register user using `/auth/register`
2. Login user using `/auth/login`
3. Store token:

```javascript
localStorage.setItem("token", data.access_token);
```

4. Send token in API requests:

```javascript
Authorization: Bearer <token>
```

---

# Stripe Integration

## Start webhook listener

```bash
stripe listen --forward-to localhost:8000/webhook
```

## Trigger test event

```bash
stripe trigger checkout.session.completed
```

---

# Test Card Details

Use Stripe test card:

* Card Number: 4242 4242 4242 4242
* Expiry: Any future date
* CVC: Any 3 digits

---

# Application Flow

1. Register user
2. Login user
3. Create project (free plan limitations apply)
4. Upgrade to pro using Stripe
5. Webhook updates subscription status
6. Access premium features

---

# Common Issues

## Login not working

Ensure frontend uses:

```text
http://127.0.0.1:8000/auth/login
```

## Webhook not working

* Ensure backend is running
* Use correct webhook secret from Stripe CLI

## Password error (bcrypt)

* Password must be less than 72 characters

---

# Project Structure

```
Saas Application/
│
├── backend/
│   ├── app/
│   ├── main.py
│   ├── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── package.json
│
└── README.md
```

---

# Author

Gowtham

---

# Future Improvements

* Email verification
* Password reset
* Admin dashboard UI
* Deployment setup (Render, Vercel)
* Stripe live mode
