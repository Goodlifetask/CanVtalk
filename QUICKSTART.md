# Amicable - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for frontend development)
- Git

### 1. Clone and Setup

```bash
cd c:\Users\cam\Desktop\APPS\canvtalk

# Copy environment file
copy backend\.env.example backend\.env
```

### 2. Configure Environment

Edit `backend\.env` and add your API keys:

```env
# Required
GEMINI_API_KEY=your-gemini-api-key-here
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here

# Optional (for production)
STRIPE_SECRET_KEY=sk_test_...
SENTRY_DSN=https://...
```

### 3. Start with Docker

```bash
# Start all services (PostgreSQL, Redis, Backend)
docker-compose up -d

# Run database migrations
docker-compose exec backend alembic upgrade head

# View logs
docker-compose logs -f backend
```

**Backend is now running at:** http://localhost:8000  
**API Docs:** http://localhost:8000/docs

### 4. Start Frontend (Optional)

```bash
# Install dependencies
npm install

# Start web app
cd apps/web
npm run dev
```

**Web app:** http://localhost:3000

---

## 📱 Using the Application

### Create a Mediation Session

1. **Register/Login** at http://localhost:3000
2. **Click "Create Session"** on dashboard
3. **Share your story** (minimum 50 characters)
4. **Get invite code** to share with the other person
5. **Wait for them to join** with their story
6. **Start mediation** - AI will analyze and facilitate

### Join a Mediation Session

1. **Register/Login**
2. **Click "Join Session"**
3. **Enter invite code** from the other person
4. **Share your story**
5. **Enter mediation** - AI has already analyzed both perspectives

---

## 🧪 Testing the API

### Register a User

```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123",
    "full_name": "Test User"
  }'
```

### Login

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

### Create Session

```bash
curl -X POST http://localhost:8000/api/v1/sessions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "story": "I felt hurt when my roommate used my belongings without asking..."
  }'
```

---

## 🛠️ Development Commands

### Backend

```bash
# Start backend only
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

# Run migrations
alembic upgrade head

# Create new migration
alembic revision --autogenerate -m "description"
```

### Frontend

```bash
# Install all packages
npm install

# Start all apps
npm run dev

# Build for production
npm run build

# Lint
npm run lint
```

---

## 📦 Project Structure

```
amicable/
├── backend/          # FastAPI backend
│   ├── routers/      # API endpoints
│   ├── alembic/      # Database migrations
│   └── main.py       # App entry point
├── execution/        # AI mediation scripts
├── directives/       # SOPs
├── apps/
│   ├── web/          # React web app
│   └── mobile/       # React Native app
└── packages/
    ├── ui/           # Shared components
    ├── api-client/   # API client
    └── types/        # TypeScript types
```

---

## 🔒 Security Notes

- All messages are **end-to-end encrypted**
- JWT tokens expire after 30 minutes
- Passwords are hashed with bcrypt
- CORS is configured for security
- Rate limiting is enabled

---

## 🚨 Troubleshooting

### Backend won't start

```bash
# Check if ports are available
netstat -ano | findstr :8000
netstat -ano | findstr :5432
netstat -ano | findstr :6379

# Restart Docker
docker-compose down
docker-compose up -d
```

### Database connection error

```bash
# Check PostgreSQL is running
docker-compose ps

# View PostgreSQL logs
docker-compose logs postgres
```

### Frontend build errors

```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

---

## 📚 Next Steps

1. **Test the full flow** - Create and join a session
2. **Customize AI prompts** in `execution/ai_mediator.py`
3. **Add Stripe keys** for payment processing
4. **Deploy to DigitalOcean** using GitHub Actions
5. **Build mobile apps** with Expo

---

## 🆘 Need Help?

- **API Documentation:** http://localhost:8000/docs
- **Check logs:** `docker-compose logs -f`
- **View database:** Use pgAdmin or DBeaver with connection string from `.env`

---

**You're all set!** 🎉 Start mediating conflicts with AI.
