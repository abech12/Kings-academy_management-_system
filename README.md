# Kings Academy School Management System

A full-stack school management system developed to support digital school administration and academic management at Kings Academy.

## Tech Stack

**Frontend**
- Next.js
- React.js
- TypeScript

**Backend**
- Python
- Django
- Django REST Framework

## Project Structure

```text
project/
├── backend/
│   ├── core/
│   ├── school_api/
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/
│   ├── app/
│   ├── public/
│   ├── package.json
│   └── next.config.ts
│
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations and start Django:

```bash
python manage.py migrate
python manage.py runserver
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open your browser at `http://localhost:3000`.

## Developer

**Habtamu Wossen**  
Full Stack Developer | Laravel, React & Python

Developed for Kings Academy.

---

**Note:** This project is under development. More features and improvements will be added as development progresses.
