<div align="center">

# 🌌 BaigVerse
### Modern Full-Stack Social Media Platform

<img src="https://img.shields.io/badge/Django-Backend-green?style=for-the-badge&logo=django">
<img src="https://img.shields.io/badge/HTML5-Frontend-orange?style=for-the-badge&logo=html5">
<img src="https://img.shields.io/badge/CSS3-Styling-blue?style=for-the-badge&logo=css3">
<img src="https://img.shields.io/badge/JavaScript-Interactive-yellow?style=for-the-badge&logo=javascript">
<img src="https://img.shields.io/badge/SQLite-Database-lightblue?style=for-the-badge&logo=sqlite">

<br><br>

> 🚀 A sleek, responsive, and feature-rich social media web application built using Django, HTML, CSS, and JavaScript.

<br>

### ✨ Connect • Share • Inspire ✨

</div>

---

# 📖 About BaigVerse

BaigVerse is a modern full-stack social media platform where users can:

- Create profiles
- Upload posts with images
- Like and comment on posts
- Follow other users
- Switch between dark/light themes
- Experience smooth real-time interactions using AJAX

This project is designed to showcase:
- Full Stack Development
- Django Backend Skills
- Frontend UI/UX Design
- Database Management
- Authentication Systems
- Real-world Social Media Features

---

# 🔥 Features

## 🔐 Authentication System
- User Signup
- User Login
- Logout Functionality
- Secure Password Hashing
- Session Authentication

---

## 👤 User Profiles
- Custom User Profiles
- Profile Picture Upload
- User Bio
- Followers & Following Count
- Edit Profile Page

---

## 📝 Posts System
- Create Posts
- Upload Images
- Edit Posts
- Delete Posts
- Responsive Feed Layout
- Timestamp Support

---

## ❤️ Interactive Features
- AJAX Like/Unlike System
- Real-Time Comments
- Delete Comments
- Dynamic Follow/Unfollow
- Instant UI Updates Without Reload

---

## 🎨 Modern UI/UX
- Fully Responsive Design
- Mobile Friendly
- Sidebar Navigation
- Dark/Light Mode
- Smooth Animations
- Clean Modern Layout

---

# 🖼️ Logo Preview

<p align="center">
  <img src="logo.png" width="250">
</p>

---

# 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| Django | Backend Framework |
| HTML5 | Frontend Structure |
| CSS3 | Styling |
| JavaScript | Dynamic Features |
| SQLite | Database |
| Pillow | Image Upload Handling |

---

# 📂 Complete Project Structure

```bash
BaigVerse/
│
├── .venv/
├── requirements.txt
├── manage.py
├── db.sqlite3
│
├── social_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── social_app/
│   ├── migrations/
│   │
│   ├── templates/
│   │   └── social_app/
│   │       ├── base.html
│   │       ├── feed.html
│   │       ├── profile.html
│   │       ├── edit_profile.html
│   │       ├── post_detail.html
│   │       ├── edit_post.html
│   │       ├── post_confirm_delete.html
│   │       ├── login.html
│   │       └── signup.html
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   │
│   │   ├── js/
│   │   │   └── app.js
│   │   │
│   │   └── images/
│   │       └── default_avatar.png
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
└── media/
    ├── profile_pics/
    └── post_images/
```

---

# ⚡ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/BaigVerse.git
cd BaigVerse
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
```

---

## 3️⃣ Activate Virtual Environment

### Windows
```bash
.venv\Scripts\activate
```

### Linux / Mac
```bash
source .venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5️⃣ Apply Database Migrations

```bash
python manage.py migrate
```

---

## 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

## 7️⃣ Run Development Server

```bash
python manage.py runserver
```

---

# 🌐 URLs

| Page | URL |
|---|---|
| Home | http://127.0.0.1:8000 |
| Admin Panel | http://127.0.0.1:8000/admin |

---

# ❤️ Core Functionalities

✅ Authentication System  
✅ User Profiles  
✅ Posts & Comments  
✅ Like/Unlike System  
✅ Follow/Unfollow  
✅ AJAX Operations  
✅ Dark/Light Theme  
✅ Image Uploads  
✅ Responsive UI  

---

# 📦 Database Models

## User Profile
- Username
- Email
- Password
- Bio
- Profile Picture

## Posts
- User
- Caption
- Post Image
- Created Date

## Comments
- User
- Post
- Comment Text

## Likes
- User
- Post

## Followers
- Follower User
- Following User

---

# 🔥 AJAX Features

## ❤️ Like System
Users can like/unlike posts instantly without refreshing the page.

## 👥 Follow System
Users can follow/unfollow dynamically with real-time counter updates.

## 💬 Comments
Comments appear instantly with smooth animations.

---

# 🌙 Theme System

BaigVerse supports:

- ☀️ Light Mode
- 🌑 Dark Mode

Theme preference is stored using:
```javascript
localStorage
```

---

# 🧪 Testing

Run all automated tests:

```bash
python manage.py test
```

---

# 🚀 Deployment Guide

BaigVerse can be deployed on:

- Render
- Railway
- PythonAnywhere
- VPS + Nginx + Gunicorn

---

# 🔒 Production Security

## settings.py

```python
DEBUG = False

ALLOWED_HOSTS = [
    'yourdomain.com',
]

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

---

# 📸 Future Improvements

- 💬 Real-Time Chat
- 🔔 Notifications
- 🎥 Stories/Reels
- 🤖 AI Caption Generator
- 🌍 Explore Page
- 📱 Mobile Application

---

# 👨‍💻 Author

## Haider Ali

### 🌌 BaigVerse — Connect Beyond Limits

---

# ⭐ Support

If you like this project:

⭐ Star the repository  
🍴 Fork the project  
🛠️ Contribute to improvements  

---

<div align="center">

# 🚀 BaigVerse
### Connect • Share • Inspire

</div>