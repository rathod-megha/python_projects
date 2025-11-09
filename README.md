# 🧠 Django Quiz & Events App

A full-stack Django web application to manage **quizzes and events** — built using **Django**, **SQLite**, and **Tailwind CSS**.

---

## 🚀 Features

### 🧩 Quiz System
- List available quizzes
- Attempt quiz dynamically (MCQ / True-False)
- Auto-score submission
- View past attempts (“My Quiz History”)
- Admin/staff dashboard to add new quizzes & questions

### 🎉 Events Section
- Displays upcoming events with title, date, and location

### 👤 Authentication
- Signup, Login, Logout
- Each user has their own quiz history

---

## 🛠️ Tech Stack
| Component | Technology |
|------------|-------------|
| Backend | Django (latest stable) |
| Database | SQLite |
| Frontend | Django Templates + Tailwind CSS |
| Authentication | Django built-in auth |
| Optional API | Django REST Framework (can be added) |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone & Install
```bash
git clone https://github.com/YOUR_USERNAME/quiz-events-app.git
cd quiz-events-app
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate
pip install -r requirements.txt
2️⃣ Migrate & Run
bash
Copy code
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
Visit:

🏠 http://127.0.0.1:8000/ → Home (Quizzes)

🎟️ http://127.0.0.1:8000/events/ → Events

🔑 http://127.0.0.1:8000/login/ → Login

⚙️ http://127.0.0.1:8000/dashboard/ → Admin Dashboard (for staff only)

🧪 Sample Data (optional)
You can create sample quizzes and events through:

/admin (Django admin)

/dashboard (for staff)

📁 Folder Structure

Copy code
core/         → main project config  
quiz/         → quiz app (models, views, forms, templates)  
events/       → events app (models, views, templates)  
templates/    → global templates (base.html, auth/)  


