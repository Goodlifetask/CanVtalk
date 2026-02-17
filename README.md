# Amicable - AI-Powered Conflict Mediation Ecosystem

**Amicable** is a cross-platform (Web, iOS, Android) AI-powered mediation platform that helps people resolve mild-to-moderate disputes through intelligent, empathetic AI mediation.

## 🎯 Core Features

- **Real-time AI Mediation** - Text-based conflict resolution with emotional intelligence
- **Conflict Type Detection** - Adaptive mediation strategies based on dispute type
- **Behavioral Insights** - Personalized communication analysis for both parties
- **Therapist Escalation** - Automatic referral for severe cases
- **End-to-End Encryption** - Privacy-first architecture
- **Cross-Platform** - Seamless experience on Web, iOS, and Android

## 🏗️ Architecture

### Monorepo Structure
```
amicable/
├── apps/
│   ├── mobile/          # React Native (iOS + Android)
│   └── web/             # React PWA
├── packages/
│   ├── ui/              # Shared components
│   ├── api-client/      # API/WebSocket client
│   ├── types/           # TypeScript types
│   └── utils/           # Shared utilities
├── backend/             # FastAPI backend
├── directives/          # SOPs (Gemini architecture)
└── execution/           # Python scripts (Gemini architecture)
```

### Tech Stack

**Backend:**
- Python 3.11+ with FastAPI
- PostgreSQL 15+ with pgvector
- Redis 7+ for caching
- Google Gemini 2.0 Flash API

**Frontend:**
- React Native 0.73+ (Mobile)
- React 18+ with Vite (Web)
- TypeScript monorepo (Turborepo)
- Zustand for state management

**Infrastructure:**
- DigitalOcean App Platform
- DigitalOcean Managed PostgreSQL & Redis
- Cloudflare CDN
- GitHub Actions CI/CD

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 15+
- Redis 7+
- Git

### Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your credentials

# Run database migrations
alembic upgrade head

# Start development server
uvicorn main:app --reload
```

### Frontend Setup (Mobile)

```bash
# Navigate to mobile app
cd apps/mobile

# Install dependencies
npm install

# Start Metro bundler
npm start

# Run on iOS
npm run ios

# Run on Android
npm run android
```

### Frontend Setup (Web)

```bash
# Navigate to web app
cd apps/web

# Install dependencies
npm install

# Start development server
npm run dev
```

## 📋 Development Workflow

This project follows the **Gemini 3-Layer Architecture**:

1. **Directives** (`directives/`) - SOPs and instructions
2. **Orchestration** - AI agent decision-making
3. **Execution** (`execution/`) - Deterministic Python scripts

See `gemini.md` for detailed architecture documentation.

## 🔒 Security & Privacy

- End-to-end encryption for all messages
- Screenshot deterrence mechanisms
- Legal disclaimers and mutual accountability agreements
- GDPR compliance
- Mandatory reporting for abuse/violence (with consent)

## 📄 License

Proprietary - All rights reserved

## 🤝 Contributing

This is a private project. Contact the team for contribution guidelines.

## 📞 Support

For support, email: support@amicable.app
