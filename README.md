# 📸 Color Feed - PhotoShare Social Media Platform

<div align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.118-009688?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-1.50-FF4B4B?style=for-the-badge&logo=streamlit)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**🌈 A vibrant, cheerful social media platform for sharing photos and videos! ✨**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [API Docs](#-api-documentation) • [Contributing](#-contributing)

</div>

---

## 🎨 About Color Feed

Color Feed is a modern, full-stack social media application that brings joy through its colorful design and seamless user experience. Built with cutting-edge technologies, it allows users to share their favorite moments through photos and videos with a community.

### ✨ Why Color Feed?

- 🎨 **Vibrant UI** - Eye-catching, cheerful design that makes browsing a pleasure
- ⚡ **Lightning Fast** - Powered by FastAPI's async capabilities
- 🔐 **Secure** - JWT-based authentication with FastAPI-Users
- ☁️ **Cloud CDN** - ImageKit integration for optimized media delivery
- 📱 **Responsive** - Beautiful on all screen sizes
- 🚀 **Modern Stack** - Latest Python technologies

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    🌐 Frontend (Port 8501)                   │
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ 🏠 Feed Page │  │ 📸 Upload    │  │ 🔐 Login     │      │
│  │              │  │    Page      │  │    Page      │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                     Streamlit                                │
└─────────────────────────────┬───────────────────────────────┘
                              │ HTTP Requests
                              │
┌─────────────────────────────▼───────────────────────────────┐
│                    ⚙️ Backend API (Port 8000)               │
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ 🔑 Auth      │  │ 📤 Upload    │  │ 📥 Feed      │      │
│  │   Routes     │  │   Endpoint   │  │   Endpoint   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│                     FastAPI                                  │
└─────────────┬───────────────────────────────┬───────────────┘
              │                               │
              │                               │
    ┌─────────▼─────────┐         ┌──────────▼──────────┐
    │  💾 Database      │         │  ☁️ ImageKit CDN   │
    │                   │         │                     │
    │  ┌─────────────┐  │         │  ┌───────────────┐ │
    │  │ 👤 Users    │  │         │  │ 📸 Photos     │ │
    │  │ 📝 Posts    │  │         │  │ 🎥 Videos     │ │
    │  └─────────────┘  │         │  └───────────────┘ │
    │   SQLite          │         │                     │
    └───────────────────┘         └─────────────────────┘
```

---

## 🌟 Features

### 🔐 Authentication
- ✅ User registration with email validation
- ✅ Secure login with JWT tokens (1-hour session)
- ✅ Password hashing with bcrypt
- ✅ Session management
- ✅ Protected routes

### 📤 Upload & Share
- ✅ Upload photos (PNG, JPG, JPEG)
- ✅ Upload videos (MP4, AVI, MOV, MKV, WEBM)
- ✅ Add captions to posts
- ✅ Real-time preview before posting
- ✅ Cloud storage via ImageKit CDN
- ✅ Automatic file optimization

### 🏠 Social Feed
- ✅ View all posts from all users
- ✅ Chronological feed (newest first)
- ✅ See user information with each post
- ✅ Delete your own posts
- ✅ Colorful, engaging card design
- ✅ Smooth animations and transitions

### 🎨 User Experience
- ✅ Bright, cheerful color scheme
- ✅ Animated gradient backgrounds
- ✅ Intuitive navigation
- ✅ User profile in sidebar
- ✅ Responsive design
- ✅ Loading states and feedback

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose | Version |
|------------|---------|---------|
| ![FastAPI](https://img.shields.io/badge/-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) | REST API Framework | 0.118+ |
| ![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white) | Programming Language | 3.13 |
| ![SQLAlchemy](https://img.shields.io/badge/-SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white) | ORM | 2.0+ |
| ![SQLite](https://img.shields.io/badge/-SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white) | Database | Async |
| ![Uvicorn](https://img.shields.io/badge/-Uvicorn-499848?style=flat-square) | ASGI Server | 0.37+ |

### Frontend
| Technology | Purpose | Version |
|------------|---------|---------|
| ![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) | Web Framework | 1.50+ |
| ![CSS](https://img.shields.io/badge/-CSS3-1572B6?style=flat-square&logo=css3&logoColor=white) | Styling | 3 |

### Cloud Services
| Service | Purpose |
|---------|---------|
| ![ImageKit](https://img.shields.io/badge/-ImageKit-FF4B4B?style=flat-square) | CDN & Media Storage |

### Authentication
| Technology | Purpose |
|------------|---------|
| FastAPI-Users | User Management |
| JWT | Token Authentication |
| bcrypt | Password Hashing |

---

## 📦 Installation

### Prerequisites

- Python 3.13 or higher
- Git
- ImageKit account (free tier available)

### Step 1: Clone the Repository

```bash
git clone https://github.com/ayushh9999/Color-Feed.git
cd Color-Feed
```

### Step 2: Set Up Virtual Environment

```bash
# Using uv (recommended)
uv venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Or using venv
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

### Step 3: Install Dependencies

```bash
# Using uv (faster)
uv sync

# Or using pip
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
# ImageKit Configuration
IMAGEKIT_PRIVATE_KEY=your_private_key_here
IMAGEKIT_PUBLIC_KEY=your_public_key_here
IMAGEKIT_URL=https://ik.imagekit.io/your_imagekit_id

# Database (optional - defaults to SQLite)
DATABASE_URL=sqlite+aiosqlite:///./test.db

# JWT Secret (change in production!)
SECRET=your_super_secret_key_here
```

> 🔑 **Get ImageKit Credentials**: Sign up at [ImageKit.io](https://imagekit.io/) and get your keys from the dashboard.

### Step 5: Initialize Database

The database will be created automatically on first run!

---

## 🚀 Usage

### Starting the Backend Server

```bash
# Navigate to project directory
cd FastAPIPhotoVideoSharing

# Start FastAPI backend
python main.py
```

The API will be available at:
- 🌐 API: `http://localhost:8000`
- 📚 Swagger Docs: `http://localhost:8000/docs`
- 📖 ReDoc: `http://localhost:8000/redoc`

### Starting the Frontend

Open a **new terminal** and run:

```bash
# Make sure you're in the project directory
cd FastAPIPhotoVideoSharing

# Start Streamlit frontend
streamlit run frontend.py
```

The app will open automatically at `http://localhost:8501`

---

## 📱 Demo

### 🔐 Login Page
<div align="center">

```
┌───────────────────────────────────────┐
│                                       │
│         📸 PhotoShare                 │
│   Share your colorful moments!        │
│                                       │
│   ┌─────────────────────────────┐   │
│   │  📧 Email Address           │   │
│   │  [_____________________]    │   │
│   │                             │   │
│   │  🔒 Password                │   │
│   │  [_____________________]    │   │
│   │                             │   │
│   │  [🚀 Login]  [✨ Sign Up]  │   │
│   └─────────────────────────────┘   │
│                                       │
│   📷 Photos  🎥 Videos  🌟 Connect   │
└───────────────────────────────────────┘
```

</div>

### 📤 Upload Page
- Drag & drop file upload
- Real-time preview
- Caption input
- One-click sharing

### 🏠 Feed Page
- Colorful post cards
- User avatars and names
- Photo/video display
- Delete option (for your posts)

---

## 📚 API Documentation

### Authentication Endpoints

#### Register New User
```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword123"
}
```

**Response:** `201 Created`

#### Login
```http
POST /auth/jwt/login
Content-Type: application/x-www-form-urlencoded

username=user@example.com&password=securepassword123
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Post Endpoints

#### Upload Media
```http
POST /upload
Authorization: Bearer {token}
Content-Type: multipart/form-data

file: [binary file]
caption: "Check out this amazing photo!"
```

**Response:**
```json
{
  "id": "uuid-here",
  "user_id": "uuid-here",
  "caption": "Check out this amazing photo!",
  "url": "https://ik.imagekit.io/...",
  "file_type": "image",
  "created_at": "2025-11-03T10:30:00"
}
```

#### Get Feed
```http
GET /feed
Authorization: Bearer {token}
```

**Response:**
```json
{
  "posts": [
    {
      "id": "uuid",
      "user_id": "uuid",
      "caption": "Beautiful sunset!",
      "url": "https://ik.imagekit.io/...",
      "file_type": "image",
      "email": "user@example.com",
      "is_owner": true,
      "created_at": "2025-11-03T10:30:00"
    }
  ]
}
```

#### Delete Post
```http
DELETE /posts/{post_id}
Authorization: Bearer {token}
```

**Response:**
```json
{
  "success": true,
  "message": "Post deleted successfully"
}
```

---

## 📁 Project Structure

```
FastAPIPhotoVideoSharing/
│
├── 📄 main.py                 # Backend server entry point
├── 📄 frontend.py             # Streamlit frontend application
├── 📄 pyproject.toml          # Project dependencies (uv)
├── 📄 .env                    # Environment variables (create this)
├── 📄 README.md               # This file!
├── 📄 DOCUMENTATION_ADDED.md  # Code documentation guide
│
├── 📁 app/                    # Backend application package
│   ├── 📄 __init__.py
│   ├── 📄 app.py             # FastAPI routes & endpoints
│   ├── 📄 db.py              # Database models & session
│   ├── 📄 users.py           # Authentication & user management
│   ├── 📄 schemas.py         # Pydantic data models
│   └── 📄 images.py          # ImageKit configuration
│
├── 📁 .venv/                  # Virtual environment (created by you)
└── 📄 test.db                 # SQLite database (auto-created)
```

---

## 🔧 Configuration

### Database Configuration

By default, the app uses SQLite. To use PostgreSQL:

1. Install async PostgreSQL driver:
```bash
uv add asyncpg
```

2. Update `.env`:
```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname
```

### ImageKit Configuration

1. Sign up at [ImageKit.io](https://imagekit.io/)
2. Navigate to Developer Options → Keys
3. Copy your:
   - Private Key
   - Public Key
   - URL Endpoint
4. Add them to `.env`

### JWT Secret

⚠️ **Important for Production:**
- Change the `SECRET` in `app/users.py` or use environment variable
- Use a long, random string (32+ characters)
- Never commit secrets to version control

---

## 🐛 Troubleshooting

### Port Already in Use

**Problem:** `Address already in use` error

**Solution:**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /F /PID <PID>

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Database Locked

**Problem:** `database is locked` error

**Solution:**
- Close any other connections to the database
- Delete `test.db` and restart the app (⚠️ loses data)

### ImageKit Upload Fails

**Problem:** Upload returns 500 error

**Solution:**
- Check your ImageKit credentials in `.env`
- Ensure your ImageKit account is active
- Check file size limits (free tier: 20MB per file)

### Module Not Found

**Problem:** `ModuleNotFoundError`

**Solution:**
```bash
# Reinstall dependencies
uv sync
# or
pip install -r requirements.txt
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. 🍴 Fork the repository
2. 🌿 Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. ✍️ Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🎉 Open a Pull Request

### Development Guidelines

- ✅ Follow PEP 8 style guide
- ✅ Add comments for complex logic
- ✅ Write docstrings for functions
- ✅ Test your changes thoroughly
- ✅ Update documentation if needed

---

## 🗺️ Roadmap

### 🎯 Current Features (v1.0)
- ✅ User authentication
- ✅ Photo/video upload
- ✅ Social feed
- ✅ Post deletion

### 🚀 Upcoming Features (v2.0)
- ⏳ User profiles with bio
- ⏳ Follow/unfollow users
- ⏳ Like and comment system
- ⏳ Direct messaging
- ⏳ Search functionality
- ⏳ Hashtag support
- ⏳ Notification system
- ⏳ Email verification
- ⏳ Password reset via email

### 🌟 Future Ideas (v3.0)
- ⏳ Stories feature
- ⏳ Video calls
- ⏳ Mobile app (React Native)
- ⏳ Advanced analytics
- ⏳ Content moderation
- ⏳ Multiple image uploads
- ⏳ Image filters and editing

---

## 📝 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025 Ayush Mondal

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 👨‍💻 Author

**Ayush Mondal**

- GitHub: [@ayushh9999](https://github.com/ayushh9999)
- Project: [Color Feed](https://github.com/ayushh9999/Color-Feed)

---

## 🙏 Acknowledgments

- **FastAPI** - For the amazing async web framework
- **Streamlit** - For making beautiful UIs easy
- **ImageKit** - For reliable CDN services
- **FastAPI-Users** - For authentication made simple
- **Tech With Tim** - For inspiration and guidance

---

## 📊 Project Stats

![GitHub Stars](https://img.shields.io/github/stars/ayushh9999/Color-Feed?style=social)
![GitHub Forks](https://img.shields.io/github/forks/ayushh9999/Color-Feed?style=social)
![GitHub Issues](https://img.shields.io/github/issues/ayushh9999/Color-Feed)
![GitHub Pull Requests](https://img.shields.io/github/issues-pr/ayushh9999/Color-Feed)

---

## 💬 Support

Having issues? Need help?

1. 📖 Check the [Troubleshooting](#-troubleshooting) section
2. 🔍 Search [existing issues](https://github.com/ayushh9999/Color-Feed/issues)
3. 💡 [Create a new issue](https://github.com/ayushh9999/Color-Feed/issues/new)

---

<div align="center">

### 🌟 Star this repo if you like it! 🌟

**Made with ❤️ and Python 🐍**

</div>
