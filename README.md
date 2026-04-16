# 📦 Inventory Management System

A full-stack **Inventory Management System** built using **FastAPI (Python)** for the backend and **React (Tailwind CSS)** for the frontend.
This project helps manage products, stock, sales, and purchases efficiently with a modern UI and scalable backend.

---

## 🚀 Features

* 🔐 User Authentication (Login & Registration)
* 📦 Product Management (Add, Update, Delete)
* 📊 Stock Management
* 💰 Sales & Purchase Tracking
* 📁 Asset Management
* 🌐 REST API Integration
* ⚡ Fast and Responsive UI
* 🔄 Backend-Frontend Integration

---

## 🛠️ Tech Stack

### Frontend

* React.js
* Tailwind CSS
* Axios

### Backend

* FastAPI
* Python
* SQLAlchemy
* Pydantic

### Database

* SQLite / MySQL

---

## 📂 Project Structure

```
INVENTORY/
│
├── routes/                # API routes (modular structure)
│   ├── product_routes.py
│   ├── user_routes.py
│
├── stockmaster-pro/       # React Frontend
│   ├── src/
│   ├── public/
│   ├── package.json
│
├── models.py              # Database models
├── schemas.py             # Data validation schemas
├── database.py            # Database connection
├── main.py                # FastAPI entry point
├── requirements.txt       # Python dependencies
├── README.md
```

---

## ⚙️ Installation & Setup

### 🔹 Backend Setup (FastAPI)

```bash
# Create virtual environment
python -m venv venv

# Activate environment
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload
```

👉 Backend runs on:
`http://127.0.0.1:8000`

👉 API Docs:
`http://127.0.0.1:8000/docs`

---

### 🔹 Frontend Setup (React)

```bash
cd stockmaster-pro

npm install
npm start
```

👉 Frontend runs on:
`http://localhost:3000`

---

## 🔗 API Endpoints (Sample)

| Method | Endpoint       | Description      |
| ------ | -------------- | ---------------- |
| GET    | /products      | Get all products |
| POST   | /products      | Add new product  |
| PUT    | /products/{id} | Update product   |
| DELETE | /products/{id} | Delete product   |

---

## 🔐 Future Enhancements

* ✅ JWT Authentication
* 📊 Dashboard Analytics (Charts)
* 💳 Payment Gateway Integration
* ☁️ Cloud Deployment (AWS / Vercel / Render)
* 📱 Mobile Responsive Optimization

---

## 🧑‍💻 Author

**Tejas Thakare**
MSc Computer Science | Full Stack Developer


---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub and share it!

---
