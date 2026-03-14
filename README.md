# Flask Assignment — Full Stack (Node.js + Flask + Docker)

A full-stack application with a **Node.js/Express frontend** and a **Flask Python backend**, connected via Docker Compose on a shared bridge network.

## Architecture

```
Browser
  │
  ▼
Node.js / Express (port 3000)
  │  POST /process (JSON via Axios)
  ▼
Flask / Gunicorn (port 5000)
  │
  └── Returns processed JSON response
```

Both services run in Docker containers on the same `app-network` bridge network. The frontend uses the service name `backend` (not `localhost`) to reach Flask inside Docker.

---

## Project Structure

```
project/
├── frontend/
│   ├── server.js           # Express server
│   ├── package.json
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── views/
│   │   └── index.ejs       # EJS template (form + results)
│   └── public/
│       └── css/
│           └── style.css
├── backend/
│   ├── app.py              # Flask application
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── docker-compose.yaml
├── .gitignore
└── README.md
```

---

## Quick Start

### Option 1: Docker Compose (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/flask-assignment.git
cd flask-assignment

# Build and start both services
docker compose up --build

# Visit the app
open http://localhost:3000
```

### Option 2: Run Locally (without Docker)

**Backend (Flask):**
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
# Flask runs on http://localhost:5000
```

**Frontend (Node.js):**
```bash
cd frontend
npm install
FLASK_BACKEND_URL=http://localhost:5000 node server.js
# Express runs on http://localhost:3000
```

---

## Docker Hub

Images are published to Docker Hub:

```bash
# Pull and run directly from Docker Hub
docker pull yourdockerhubusername/flask-assignment-frontend:latest
docker pull yourdockerhubusername/flask-assignment-backend:latest
```

### Push your own images

```bash
# Login
docker login

# Build and tag
docker build -t yourdockerhubusername/flask-assignment-backend:latest ./backend
docker build -t yourdockerhubusername/flask-assignment-frontend:latest ./frontend

# Push
docker push yourdockerhubusername/flask-assignment-backend:latest
docker push yourdockerhubusername/flask-assignment-frontend:latest
```

> Replace `yourdockerhubusername` with your actual Docker Hub username in both the commands above and in `docker-compose.yaml`.

---

## API Reference

### POST `/process` (Flask backend)

**Request Body (JSON):**
```json
{
  "first_name": "Jane",
  "last_name": "Doe",
  "email": "jane@university.edu",
  "age": 21,
  "gpa": 3.8,
  "department": "Computer Science",
  "year": 2,
  "bio": "Optional bio text"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Welcome, Jane Doe! Your registration has been received.",
  "student": {
    "full_name": "Jane Doe",
    "email": "jane@university.edu",
    "department": "Computer Science",
    "year": 2,
    "gpa": 3.8,
    "age": 21,
    "status": "Dean's List"
  },
  "processed_by": "v1.0",
  "timestamp": "2024-01-15 10:30:00"
}
```

---

## GitHub Setup

```bash
git init
git add .
git commit -m "Initial commit: Node.js frontend + Flask backend + Docker"
git branch -M main
git remote add origin https://github.com/yourusername/flask-assignment.git
git push -u origin main
```

---

## Environment Variables

| Variable | Service | Default | Description |
|---|---|---|---|
| `PORT` | Frontend | `3000` | Express server port |
| `FLASK_BACKEND_URL` | Frontend | `http://backend:5000` | Flask backend URL |
| `FLASK_ENV` | Backend | `production` | Flask environment |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Node.js 18, Express 4, EJS, Axios |
| Backend | Python 3.11, Flask 3, Gunicorn |
| Container | Docker, Docker Compose |
| Network | Docker bridge (`app-network`) |
