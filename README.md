# 🚀 Polls App (Django)

A modern, high-performance, and beautifully styled voting/polling application built with **Django**.

## ✨ Features
- **Clean & Modern UI**: Sleek card layouts, smooth transitions, and responsive design for all devices.
- **Optimized Database**: Indexed models and prefetch queries to prevent N+1 queries and ensure blazing-fast load times.
- **Built-in Caching**: Homepage caching (15-minute TTL) for high-traffic scalability.
- **Secure Voting**: Atomic vote increments using Django `F()` expressions to prevent race conditions.
- **Admin Panel**: Fully integrated Django Admin for managing questions and choice options.

---

## 🛠️ Tech Stack
- **Backend**: Python 3.12, Django 6.1+
- **Database**: SQLite (Production-ready for PostgreSQL)
- **Frontend**: Custom CSS3, Modern responsive layout

---

## 🚀 Getting Started

### 1. Clone the repository & navigate into project
```bash
cd poll_django
```

### 2. Set up virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run database migrations
```bash
python manage.py migrate
```

### 5. Start the development server
```bash
python manage.py runserver 0.0.0.0:8000
```
Open your browser and visit **`http://127.0.0.1:8000/polls/`**

---

## 📱 Navigation & Usage
1. **Homepage (`/polls/`)**: View the latest active polls with publication dates.
2. **Detail Page (`/polls/<id>/`)**: Select your choice and submit your vote securely.
3. **Results Page (`/polls/<id>/results/`)**: View live vote counts and breakdown per choice.
4. **Admin Panel (`/admin/`)**: Create and manage questions and choices.

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
